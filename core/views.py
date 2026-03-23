import json
import calendar as cal_module
from datetime import date, timedelta, datetime as dt
import urllib.request
import urllib.parse

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from django.db.models import Sum
from django.http import JsonResponse
from django.views.decorators.http import require_POST
import os
from decouple import config

from django.contrib.auth.models import User
from .models import Transaction, Shift, Event, Trip, TripActivity, TripBooking, TripPlace, TripPhoto, TripTimetable, SavingsGoal
from .forms import TransactionForm, ShiftForm, EventForm, TripForm, TripActivityForm, TripBookingForm, TripPlaceForm, TripPhotoForm, TripTimetableForm, SavingsGoalForm, SavingsGoalAddAmountForm

# ─── Auth ─────────────────────────────────────────────────────────────────────

def auth_login(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        login(request, form.get_user())
        return redirect(request.GET.get('next', 'dashboard'))
    return render(request, 'auth/login.html', {'form': form})


def auth_logout(request):
    logout(request)
    return redirect('login')


def auth_register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    form = UserCreationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, f'Welcome, {user.username}!')
        return redirect('dashboard')
    return render(request, 'auth/register.html', {'form': form})


@login_required
def profile(request):
    user = request.user
    if request.method == 'POST':
        # Update email and first/last name
        user.email      = request.POST.get('email', '').strip()
        user.first_name = request.POST.get('first_name', '').strip()
        user.last_name  = request.POST.get('last_name', '').strip()
        user.save()
        messages.success(request, 'Profile updated.')
        return redirect('profile')

    stats = {
        'trips_owned':   Trip.objects.filter(owner=user).count(),
        'trips_shared':  Trip.objects.filter(members=user).count(),
        'transactions':  Transaction.objects.filter().count(),
        'events':        Event.objects.filter(done=False).count(),
    }
    return render(request, 'profile.html', {'stats': stats})


@login_required
def profile_change_password(request):
    form = PasswordChangeForm(request.user, request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        update_session_auth_hash(request, user)  # keep logged in after password change
        messages.success(request, 'Password changed successfully.')
        return redirect('profile')
    return render(request, 'profile_password.html', {'form': form})


SHIFT_COLORS = [
    ('#6366f1', 'Indigo'), ('#3b82f6', 'Blue'),   ('#10b981', 'Green'),  ('#f59e0b', 'Amber'),
    ('#ef4444', 'Red'),    ('#8b5cf6', 'Violet'),  ('#ec4899', 'Pink'),   ('#14b8a6', 'Teal'),
    ('#f97316', 'Orange'), ('#64748b', 'Slate'),
]


# ─── Dashboard ────────────────────────────────────────────────────────────────

@login_required
def dashboard(request):
    u     = request.user
    today = date.today()
    q     = request.GET.get('q', '').strip()

    my_trips       = Trip.objects.filter(owner=u).order_by('start_date')
    joined_trips   = Trip.objects.filter(members=u).exclude(owner=u).order_by('start_date')
    discover_trips = Trip.objects.filter(is_shared=True).exclude(owner=u).exclude(members=u).order_by('start_date')
    upcoming_events = Event.objects.filter(user=u, date__gte=today, done=False).order_by('date', 'time')[:5]

    search_results = None
    if q:
        from django.db.models import Q
        search_results = Trip.objects.filter(
            is_shared=True
        ).filter(
            Q(destination__icontains=q) | Q(name__icontains=q)
        ).distinct().order_by('start_date')

    context = {
        'my_trips':        my_trips,
        'joined_trips':    joined_trips,
        'discover_trips':  discover_trips,
        'upcoming_events': upcoming_events,
        'today':           today,
        'q':               q,
        'search_results':  search_results,
    }
    return render(request, 'dashboard.html', context)


# ─── Money ────────────────────────────────────────────────────────────────────

@login_required
def money_list(request):
    u     = request.user
    today = date.today()

    # ── Totals ──────────────────────────────────────────────────────────────
    total_income  = Transaction.objects.filter(user=u, type='income').aggregate(t=Sum('amount'))['t'] or 0
    total_expense = Transaction.objects.filter(user=u, type='expense').aggregate(t=Sum('amount'))['t'] or 0
    balance       = total_income - total_expense

    # ── This month ──────────────────────────────────────────────────────────
    month_income  = Transaction.objects.filter(user=u, type='income',  date__year=today.year, date__month=today.month).aggregate(t=Sum('amount'))['t'] or 0
    month_expense = Transaction.objects.filter(user=u, type='expense', date__year=today.year, date__month=today.month).aggregate(t=Sum('amount'))['t'] or 0
    month_savings = month_income - month_expense

    # ── Spending by category (this month) ───────────────────────────────────
    expense_by_category = list(
        Transaction.objects.filter(user=u, type='expense', date__year=today.year, date__month=today.month)
        .values('category').annotate(total=Sum('amount')).order_by('-total')
    )

    # ── Monthly budget progress (last 6 months bar chart) ───────────────────
    months_labels, months_income_data, months_expense_data = [], [], []
    for i in range(5, -1, -1):
        m = today.month - i
        y = today.year
        while m <= 0:
            m += 12; y -= 1
        inc = Transaction.objects.filter(user=u, type='income',  date__year=y, date__month=m).aggregate(t=Sum('amount'))['t'] or 0
        exp = Transaction.objects.filter(user=u, type='expense', date__year=y, date__month=m).aggregate(t=Sum('amount'))['t'] or 0
        months_labels.append(date(y, m, 1).strftime('%b %Y'))
        months_income_data.append(float(inc))
        months_expense_data.append(float(exp))

    # ── Recent transactions ──────────────────────────────────────────────────
    recent_transactions = Transaction.objects.filter(user=u).order_by('-date', '-created_at')[:8]

    # ── Savings goals ────────────────────────────────────────────────────────
    savings_goals = SavingsGoal.objects.filter(user=u)

    context = {
        'balance':              balance,
        'total_income':         total_income,
        'total_expense':        total_expense,
        'month_income':         month_income,
        'month_expense':        month_expense,
        'month_savings':        month_savings,
        'expense_by_category':  expense_by_category,
        'months_labels':        json.dumps(months_labels),
        'months_income':        json.dumps(months_income_data),
        'months_expense':       json.dumps(months_expense_data),
        'recent_transactions':  recent_transactions,
        'savings_goals':        savings_goals,
        'today':                today,
    }
    return render(request, 'money/list.html', context)


@login_required
def money_transactions(request):
    u        = request.user
    tx_type  = request.GET.get('type', '')
    category = request.GET.get('category', '')
    transactions = Transaction.objects.filter(user=u)
    if tx_type:
        transactions = transactions.filter(type=tx_type)
    if category:
        transactions = transactions.filter(category=category)
    context = {
        'transactions':      transactions,
        'filter_type':       tx_type,
        'filter_category':   category,
        'income_categories': Transaction.INCOME_CATEGORIES,
        'expense_categories': Transaction.EXPENSE_CATEGORIES,
    }
    return render(request, 'money/transactions.html', context)


@login_required
def money_add(request):
    form = TransactionForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        tx = form.save(commit=False)
        tx.user = request.user
        tx.save()
        messages.success(request, 'Transaction added successfully.')
        return redirect('money_list')
    return render(request, 'money/form.html', {'form': form, 'action': 'Add Transaction'})


@login_required
def money_edit(request, pk):
    tx = get_object_or_404(Transaction, pk=pk, user=request.user)
    form = TransactionForm(request.POST or None, instance=tx)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Transaction updated.')
        return redirect('money_list')
    return render(request, 'money/form.html', {'form': form, 'action': 'Edit Transaction'})


@login_required
def money_delete(request, pk):
    tx = get_object_or_404(Transaction, pk=pk, user=request.user)
    if request.method == 'POST':
        tx.delete()
        messages.success(request, 'Transaction deleted.')
    return redirect('money_list')


@login_required
def savings_goal_add(request):
    form = SavingsGoalForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        goal = form.save(commit=False)
        goal.user = request.user
        goal.save()
        messages.success(request, f'Savings goal "{goal.name}" created!')
        return redirect('money_list')
    return render(request, 'money/savings_goal_form.html', {'form': form, 'action': 'Add Goal'})


@login_required
def savings_goal_edit(request, pk):
    goal = get_object_or_404(SavingsGoal, pk=pk, user=request.user)
    form = SavingsGoalForm(request.POST or None, instance=goal)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, f'Goal "{goal.name}" updated.')
        return redirect('money_list')
    return render(request, 'money/savings_goal_form.html', {'form': form, 'action': 'Edit Goal'})


@login_required
def savings_goal_delete(request, pk):
    goal = get_object_or_404(SavingsGoal, pk=pk, user=request.user)
    if request.method == 'POST':
        goal.delete()
        messages.success(request, 'Savings goal deleted.')
    return redirect('money_list')


@login_required
def savings_goal_add_amount(request, pk):
    goal = get_object_or_404(SavingsGoal, pk=pk, user=request.user)
    if request.method == 'POST':
        form = SavingsGoalAddAmountForm(request.POST)
        if form.is_valid():
            goal.current_amount += form.cleaned_data['amount']
            goal.save()
            messages.success(request, f'Added to "{goal.name}"! Now at ¥{goal.current_amount:,.0f}.')
    return redirect('money_list')


# ─── Schedule — Visual Calendar ───────────────────────────────────────────────

@login_required
def schedule_calendar(request):
    today    = date.today()
    view     = request.GET.get('view', 'month')
    year     = int(request.GET.get('year',  today.year))
    month    = int(request.GET.get('month', today.month))

    # ── Month view ──────────────────────────────────────────────────────────
    if view == 'month':
        # Prev / next navigation
        prev_month = month - 1 or 12
        prev_year  = year - 1 if month == 1 else year
        next_month = month % 12 + 1
        next_year  = year + 1 if month == 12 else year

        raw_weeks = cal_module.monthcalendar(year, month)
        shifts    = Shift.objects.filter(user=request.user, date__year=year, date__month=month)
        events    = Event.objects.filter(user=request.user, date__year=year, date__month=month)

        shifts_by_date = {}
        for s in shifts:
            key = s.date.strftime('%Y-%m-%d')
            shifts_by_date.setdefault(key, []).append({
                'id': s.pk, 'label': s.label,
                'start': s.start_time.strftime('%H:%M'),
                'end':   s.end_time.strftime('%H:%M'),
                'color': s.color, 'notes': s.notes,
            })

        events_by_date = {}
        for e in events:
            key = e.date.strftime('%Y-%m-%d')
            events_by_date.setdefault(key, []).append({
                'id': e.pk, 'title': e.title,
                'time': e.time.strftime('%H:%M') if e.time else '',
                'location': e.location, 'notes': e.notes, 'done': e.done,
            })

        weeks = []
        for week in raw_weeks:
            days = []
            for day_num in week:
                if day_num == 0:
                    days.append({'day': '', 'date_str': '', 'shifts': [], 'events': [], 'is_today': False, 'other': True})
                else:
                    d        = date(year, month, day_num)
                    date_str = d.strftime('%Y-%m-%d')
                    days.append({
                        'day':      day_num,
                        'date_str': date_str,
                        'shifts':   shifts_by_date.get(date_str, []),
                        'events':   events_by_date.get(date_str, []),
                        'is_today': d == today,
                        'other':    False,
                    })
            weeks.append(days)

        context = {
            'view': 'month', 'year': year, 'month': month,
            'month_name':  cal_module.month_name[month],
            'weeks':       weeks,
            'today':       today,
            'prev_year':   prev_year,  'prev_month': prev_month,
            'next_year':   next_year,  'next_month': next_month,
            'shifts_json': json.dumps(shifts_by_date),
            'events_json': json.dumps(events_by_date),
            'colors':      SHIFT_COLORS,
        }
        return render(request, 'schedule/calendar.html', context)

    # ── Week view ────────────────────────────────────────────────────────────
    day       = int(request.GET.get('day', today.day))
    anchor    = date(year, month, day)
    monday    = anchor - timedelta(days=anchor.weekday())
    week_days_dates = [monday + timedelta(days=i) for i in range(7)]

    prev_monday = monday - timedelta(days=7)
    next_monday = monday + timedelta(days=7)

    shifts = Shift.objects.filter(user=request.user, date__in=week_days_dates)
    events = Event.objects.filter(user=request.user, date__in=week_days_dates)

    shifts_by_date = {}
    for s in shifts:
        key = s.date.strftime('%Y-%m-%d')
        shifts_by_date.setdefault(key, []).append({
            'id': s.pk, 'label': s.label,
            'start': s.start_time.strftime('%H:%M'),
            'end':   s.end_time.strftime('%H:%M'),
            'color': s.color, 'notes': s.notes,
        })

    events_by_date = {}
    for e in events:
        key = e.date.strftime('%Y-%m-%d')
        events_by_date.setdefault(key, []).append({
            'id': e.pk, 'title': e.title,
            'time': e.time.strftime('%H:%M') if e.time else '',
            'location': e.location, 'notes': e.notes, 'done': e.done,
        })

    week_days = []
    for d in week_days_dates:
        date_str = d.strftime('%Y-%m-%d')
        week_days.append({
            'date':     d,
            'date_str': date_str,
            'day_name': d.strftime('%a'),
            'day_num':  d.day,
            'shifts':   shifts_by_date.get(date_str, []),
            'events':   events_by_date.get(date_str, []),
            'is_today': d == today,
        })

    context = {
        'view':        'week',
        'year':        year, 'month': month, 'day': day,
        'week_days':   week_days,
        'monday':      monday,
        'today':       today,
        'prev_year':   prev_monday.year,  'prev_month': prev_monday.month, 'prev_day': prev_monday.day,
        'next_year':   next_monday.year,  'next_month': next_monday.month, 'next_day': next_monday.day,
        'week_label':  f"{monday.strftime('%b %d')} – {(monday + timedelta(days=6)).strftime('%b %d, %Y')}",
        'shifts_json': json.dumps(shifts_by_date),
        'events_json': json.dumps(events_by_date),
        'colors':      SHIFT_COLORS,
    }
    return render(request, 'schedule/calendar.html', context)


@login_required
def schedule_shift_add(request):
    if request.method == 'POST':
        form = ShiftForm(request.POST)
        if form.is_valid():
            dates_raw = form.cleaned_data['dates']
            date_list = [d.strip() for d in dates_raw.split(',') if d.strip()]
            created   = 0
            first_date = None
            for date_str in date_list:
                try:
                    d = dt.strptime(date_str, '%Y-%m-%d').date()
                    Shift.objects.create(
                        user       = request.user,
                        label      = form.cleaned_data['label'],
                        date       = d,
                        start_time = form.cleaned_data['start_time'],
                        end_time   = form.cleaned_data['end_time'],
                        color      = form.cleaned_data['color'],
                        notes      = form.cleaned_data['notes'],
                    )
                    created += 1
                    if first_date is None:
                        first_date = d
                except ValueError:
                    pass
            if created:
                messages.success(request, f'{created} shift(s) added.')
            if first_date:
                return redirect(f'/schedule/?year={first_date.year}&month={first_date.month}')
    return redirect('/schedule/')


@login_required
def schedule_shift_edit(request, pk):
    shift = get_object_or_404(Shift, pk=pk, user=request.user)
    if request.method == 'POST':
        form = ShiftForm(request.POST)
        if form.is_valid():
            shift.label      = form.cleaned_data['label']
            shift.start_time = form.cleaned_data['start_time']
            shift.end_time   = form.cleaned_data['end_time']
            shift.color      = form.cleaned_data['color']
            shift.notes      = form.cleaned_data['notes']
            shift.save()
            messages.success(request, 'Shift updated.')
            return redirect(f'/schedule/?year={shift.date.year}&month={shift.date.month}')
    return render(request, 'schedule/shift_edit.html', {'shift': shift, 'colors': SHIFT_COLORS})


@login_required
def schedule_shift_delete(request, pk):
    shift = get_object_or_404(Shift, pk=pk, user=request.user)
    year, month = shift.date.year, shift.date.month
    if request.method == 'POST':
        shift.delete()
        messages.success(request, 'Shift deleted.')
    return redirect(f'/schedule/?year={year}&month={month}')


# ─── Trips ────────────────────────────────────────────────────────────────────

@login_required
def trips_list(request):
    trips = Trip.objects.filter(
        owner=request.user
    ) | Trip.objects.filter(
        members=request.user
    )
    trips = trips.distinct().order_by('start_date')
    return render(request, 'trips/list.html', {'trips': trips, 'today': date.today()})


@login_required
def trips_add(request):
    form = TripForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        trip = form.save(commit=False)
        trip.owner = request.user
        trip.save()
        messages.success(request, 'Trip created successfully.')
        return redirect('trips_list')
    return render(request, 'trips/form.html', {'form': form, 'action': 'Create Trip'})


OPENWEATHER_KEY = config('OPENWEATHER_KEY', default='')

def _geocode(place_name):
    """Return (lat, lng) for a place name using Nominatim, or (None, None)."""
    try:
        q   = urllib.parse.quote(place_name)
        url = f'https://nominatim.openstreetmap.org/search?q={q}&format=json&limit=1'
        req = urllib.request.Request(url, headers={'User-Agent': 'PersonalManagerWeb/1.0'})
        with urllib.request.urlopen(req, timeout=5) as r:
            data = json.loads(r.read())
        if data:
            return float(data[0]['lat']), float(data[0]['lon'])
    except Exception:
        pass
    return None, None


def _get_weather(city):
    """Return list of daily weather dicts for a city (next 5 days)."""
    try:
        q   = urllib.parse.quote(city)
        url = f'https://api.openweathermap.org/data/2.5/forecast?q={q}&appid={OPENWEATHER_KEY}&units=metric&cnt=40'
        with urllib.request.urlopen(url, timeout=5) as r:
            data = json.loads(r.read())
        # Group by date and pick midday reading
        days = {}
        for item in data.get('list', []):
            d = item['dt_txt'][:10]
            if d not in days:
                days[d] = item
        return list(days.values())[:5]
    except Exception:
        return []


def _get_country(destination):
    """Return country info dict from RestCountries based on last word of destination."""
    try:
        country_name = destination.strip().split(',')[-1].strip().split()[-1]
        q   = urllib.parse.quote(country_name)
        url = f'https://restcountries.com/v3.1/name/{q}?fullText=false&fields=name,capital,currencies,languages,population,flags,timezones,idd,region'
        with urllib.request.urlopen(url, timeout=5) as r:
            data = json.loads(r.read())
        if data:
            c = data[0]
            currencies = ', '.join([v.get('name','') for v in c.get('currencies',{}).values()])
            symbols    = ', '.join([v.get('symbol','') for v in c.get('currencies',{}).values()])
            languages  = ', '.join(c.get('languages',{}).values())
            calling    = c.get('idd',{}).get('root','') + ''.join(c.get('idd',{}).get('suffixes',[])[:1])
            return {
                'name':       c['name']['common'],
                'capital':    c.get('capital',[''])[0],
                'currencies': currencies,
                'symbols':    symbols,
                'languages':  languages,
                'population': f"{c.get('population',0):,}",
                'flag':       c.get('flags',{}).get('png',''),
                'flag_emoji': c.get('flags',{}).get('alt',''),
                'timezone':   c.get('timezones',[''])[0],
                'calling':    calling,
                'region':     c.get('region',''),
            }
    except Exception:
        pass
    return None


@login_required
def trips_detail(request, pk):
    trip = get_object_or_404(Trip, pk=pk)
    # Access control: owner or member only
    if trip.owner != request.user and not trip.members.filter(pk=request.user.pk).exists():
        messages.error(request, 'You do not have access to this trip.')
        return redirect('trips_list')

    is_owner      = (trip.owner == request.user)
    is_member     = trip.members.filter(pk=request.user.pk).exists()
    activities    = trip.activities.all()
    activity_form = TripActivityForm(request.POST or None)

    if request.method == 'POST' and activity_form.is_valid():
        act      = activity_form.save(commit=False)
        act.trip = trip
        act.save()
        messages.success(request, 'Activity added.')
        return redirect('trips_detail', pk=pk)

    # Group timetable by date
    timetable_qs = trip.timetable.all()
    timetable_by_day = {}
    for item in timetable_qs:
        timetable_by_day.setdefault(item.date, []).append(item)

    # Weather — extract first city from destination
    city    = trip.destination.split('&')[0].split(',')[0].strip()
    weather = _get_weather(city)

    # Country info — extract last word after last comma
    country_info = _get_country(trip.destination)

    # Places with lat/lng for map
    places_qs = trip.places.all()
    places_json = json.dumps([
        {'name': p.name, 'notes': p.notes, 'lat': p.lat, 'lng': p.lng}
        for p in places_qs if p.lat and p.lng
    ])

    context = {
        'trip':              trip,
        'is_owner':          is_owner,
        'is_member':         is_member,
        'members':           trip.members.all(),
        'activities':        activities,
        'activity_form':     activity_form,
        'remaining':         trip.budget - trip.total_planned_cost,
        'today':             date.today(),
        'bookings':          trip.bookings.all(),
        'booking_form':      TripBookingForm(),
        'places':            places_qs,
        'place_form':        TripPlaceForm(),
        'photos':            trip.photos.all(),
        'photo_form':        TripPhotoForm(),
        'timetable_by_day':  timetable_by_day,
        'timetable_form':    TripTimetableForm(),
        'timetable_count':   timetable_qs.count(),
        'weather':           weather,
        'country_info':      country_info,
        'places_json':       places_json,
    }
    return render(request, 'trips/detail.html', context)


@login_required
def trips_add_booking(request, pk):
    trip = get_object_or_404(Trip, pk=pk)
    if request.method == 'POST':
        form = TripBookingForm(request.POST)
        if form.is_valid():
            b      = form.save(commit=False)
            b.trip = trip
            b.save()
            messages.success(request, 'Booking added.')
    return redirect('trips_detail', pk=pk)


@login_required
def trips_delete_booking(request, pk):
    booking = get_object_or_404(TripBooking, pk=pk)
    trip_pk = booking.trip.pk
    if request.method == 'POST':
        booking.delete()
        messages.success(request, 'Booking deleted.')
    return redirect('trips_detail', pk=trip_pk)


@login_required
def trips_add_place(request, pk):
    trip = get_object_or_404(Trip, pk=pk)
    if request.method == 'POST':
        form = TripPlaceForm(request.POST)
        if form.is_valid():
            p      = form.save(commit=False)
            p.trip = trip
            # Auto-geocode
            p.lat, p.lng = _geocode(p.name)
            p.save()
            messages.success(request, 'Place added.')
    return redirect('trips_detail', pk=pk)


@login_required
def trips_toggle_place(request, pk):
    place      = get_object_or_404(TripPlace, pk=pk)
    place.done = not place.done
    place.save()
    return redirect('trips_detail', pk=place.trip.pk)


@login_required
def trips_delete_place(request, pk):
    place   = get_object_or_404(TripPlace, pk=pk)
    trip_pk = place.trip.pk
    if request.method == 'POST':
        place.delete()
        messages.success(request, 'Place deleted.')
    return redirect('trips_detail', pk=trip_pk)


@login_required
def trips_photos(request, pk):
    trip = get_object_or_404(Trip, pk=pk)
    is_owner  = (trip.owner == request.user)
    is_member = trip.members.filter(pk=request.user.pk).exists()
    if not is_owner and not is_member:
        messages.error(request, 'You do not have access to this trip.')
        return redirect('trips_list')
    photos     = trip.photos.all().order_by('-uploaded_at')
    uploaders  = photos.values_list('uploaded_by__username', flat=True).distinct()
    filter_by  = request.GET.get('uploader', '')
    if filter_by:
        photos = photos.filter(uploaded_by__username=filter_by)
    photos_json = json.dumps([
        {
            'src':     p.image.url,
            'caption': p.caption or '',
            'by':      p.uploaded_by.username if p.uploaded_by else '',
            'date':    p.uploaded_at.strftime('%b %d, %Y') if p.uploaded_at else '',
        }
        for p in photos
    ])
    context = {
        'trip':        trip,
        'is_owner':    is_owner,
        'is_member':   is_member,
        'photos':      photos,
        'uploaders':   uploaders,
        'filter_by':   filter_by,
        'photo_form':  TripPhotoForm(),
        'photos_json': photos_json,
    }
    return render(request, 'trips/photos.html', context)


@login_required
def trips_add_photo(request, pk):
    trip = get_object_or_404(Trip, pk=pk)
    if trip.owner != request.user and not trip.members.filter(pk=request.user.pk).exists():
        messages.error(request, 'Only trip members can upload photos.')
        return redirect('dashboard')
    if request.method == 'POST':
        form = TripPhotoForm(request.POST, request.FILES)
        if form.is_valid():
            p             = form.save(commit=False)
            p.trip        = trip
            p.uploaded_by = request.user
            p.save()
            messages.success(request, 'Photo uploaded.')
    return redirect('trips_detail', pk=pk)


@login_required
def trips_delete_photo(request, pk):
    photo   = get_object_or_404(TripPhoto, pk=pk)
    trip_pk = photo.trip.pk
    if request.method == 'POST':
        photo.image.delete(save=False)
        photo.delete()
        messages.success(request, 'Photo deleted.')
    return redirect('trips_detail', pk=trip_pk)


@login_required
def trips_toggle_activity(request, pk):
    activity      = get_object_or_404(TripActivity, pk=pk)
    activity.done = not activity.done
    activity.save()
    return redirect('trips_detail', pk=activity.trip.pk)


@login_required
def trips_delete_activity(request, pk):
    activity = get_object_or_404(TripActivity, pk=pk)
    trip_pk  = activity.trip.pk
    if request.method == 'POST':
        activity.delete()
        messages.success(request, 'Activity deleted.')
        return redirect('trips_detail', pk=trip_pk)
    return render(request, 'confirm_delete.html', {'object': str(activity), 'cancel_url': f'/trips/{trip_pk}/'})


@login_required
def trips_delete(request, pk):
    trip = get_object_or_404(Trip, pk=pk)
    if trip.owner != request.user:
        messages.error(request, 'Only the trip owner can delete it.')
        return redirect('trips_detail', pk=pk)
    if request.method == 'POST':
        trip.delete()
        messages.success(request, f"Trip '{trip.name}' deleted.")
        return redirect('trips_list')
    return render(request, 'confirm_delete.html', {'object': str(trip), 'cancel_url': '/trips/'})


@login_required
def trips_add_member(request, pk):
    trip = get_object_or_404(Trip, pk=pk)
    if trip.owner != request.user:
        messages.error(request, 'Only the owner can add members.')
        return redirect('trips_detail', pk=pk)
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        try:
            user = User.objects.get(username=username)
            if user == request.user:
                messages.error(request, 'You are already the owner.')
            elif trip.members.filter(pk=user.pk).exists():
                messages.warning(request, f'{username} is already a member.')
            else:
                trip.members.add(user)
                messages.success(request, f'{username} added to the trip.')
        except User.DoesNotExist:
            messages.error(request, f'No user found with username "{username}".')
    return redirect('trips_detail', pk=pk)


@login_required
def trips_remove_member(request, pk, user_pk):
    trip = get_object_or_404(Trip, pk=pk)
    if trip.owner != request.user:
        messages.error(request, 'Only the owner can remove members.')
        return redirect('trips_detail', pk=pk)
    if request.method == 'POST':
        user = get_object_or_404(User, pk=user_pk)
        trip.members.remove(user)
        messages.success(request, f'{user.username} removed from the trip.')
    return redirect('trips_detail', pk=pk)


@login_required
def trips_add_timetable(request, pk):
    trip = get_object_or_404(Trip, pk=pk)
    if trip.owner != request.user and not trip.members.filter(pk=request.user.pk).exists():
        messages.error(request, 'Only trip members can add timetable items.')
        return redirect('dashboard')
    if request.method == 'POST':
        form = TripTimetableForm(request.POST)
        if form.is_valid():
            item      = form.save(commit=False)
            item.trip = trip
            item.save()
            messages.success(request, 'Timetable item added.')
    return redirect('trips_detail', pk=pk)


@login_required
def trips_edit_timetable(request, pk):
    item = get_object_or_404(TripTimetable, pk=pk)
    trip = item.trip
    if trip.owner != request.user and not trip.members.filter(pk=request.user.pk).exists():
        messages.error(request, 'Access denied.')
        return redirect('dashboard')
    if request.method == 'POST':
        form = TripTimetableForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, 'Timetable item updated.')
    return redirect('trips_detail', pk=trip.pk)


@login_required
@require_POST
def trips_delete_timetable(request, pk):
    item    = get_object_or_404(TripTimetable, pk=pk)
    trip_pk = item.trip.pk
    if item.trip.owner != request.user and not item.trip.members.filter(pk=request.user.pk).exists():
        messages.error(request, 'Access denied.')
        return redirect('dashboard')
    item.delete()
    messages.success(request, 'Timetable item deleted.')
    return redirect('trips_detail', pk=trip_pk)


@login_required
@require_POST
def trips_leave(request, pk):
    trip = get_object_or_404(Trip, pk=pk)
    if trip.owner == request.user:
        messages.error(request, 'You are the owner and cannot leave your own trip.')
    elif request.user in trip.members.all():
        trip.members.remove(request.user)
        messages.success(request, f'You have left "{trip.name}".')
    else:
        messages.info(request, 'You are not a member of this trip.')
    return redirect('dashboard')


@login_required
@require_POST
def trips_join(request, pk):
    trip = get_object_or_404(Trip, pk=pk, is_shared=True)
    if trip.owner == request.user:
        messages.info(request, 'You are the owner of this trip.')
    elif request.user in trip.members.all():
        messages.info(request, 'You are already a member of this trip.')
    else:
        trip.members.add(request.user)
        messages.success(request, f'You joined "{trip.name}"!')
    return redirect('dashboard')


@login_required
@require_POST
def trips_toggle_share(request, pk):
    trip = get_object_or_404(Trip, pk=pk, owner=request.user)
    trip.is_shared = not trip.is_shared
    trip.save()
    state = 'shared' if trip.is_shared else 'set to private'
    messages.success(request, f'"{trip.name}" is now {state}.')
    return redirect('trips_detail', pk=pk)


# ─── Events ───────────────────────────────────────────────────────────────────

@login_required
def events_list(request):
    upcoming = Event.objects.filter(user=request.user, done=False).order_by('date', 'time')
    past     = Event.objects.filter(user=request.user, done=True).order_by('-date', '-time')
    return render(request, 'events/list.html', {'upcoming': upcoming, 'past': past})


@login_required
def events_add(request):
    form = EventForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        event = form.save(commit=False)
        event.user = request.user
        event.save()
        messages.success(request, 'Event added.')
        return redirect('events_list')
    return render(request, 'events/form.html', {'form': form, 'action': 'Add Event'})


@login_required
def events_edit(request, pk):
    event = get_object_or_404(Event, pk=pk, user=request.user)
    form  = EventForm(request.POST or None, instance=event)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Event updated.')
        return redirect('events_list')
    return render(request, 'events/form.html', {'form': form, 'action': 'Edit Event'})


@login_required
def events_toggle(request, pk):
    event      = get_object_or_404(Event, pk=pk, user=request.user)
    event.done = not event.done
    event.save()
    return redirect('events_list')


@login_required
def events_delete(request, pk):
    event = get_object_or_404(Event, pk=pk, user=request.user)
    if request.method == 'POST':
        event.delete()
        messages.success(request, 'Event deleted.')
    return redirect('events_list')
