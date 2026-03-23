from django import forms
from .models import Transaction, Shift, Event, Trip, TripActivity, TripBooking, TripPlace, TripPhoto, TripTimetable, SavingsGoal


class TransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ['type', 'amount', 'category', 'description', 'date']
        widgets = {
            'type':        forms.Select(attrs={'class': 'form-input', 'id': 'id_type'}),
            'amount':      forms.NumberInput(attrs={'class': 'form-input', 'placeholder': '0.00', 'step': '0.01', 'min': '0.01'}),
            'category':    forms.Select(attrs={'class': 'form-input', 'id': 'id_category'}),
            'description': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Optional description'}),
            'date':        forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Combine both category lists for the dropdown (JS will filter by type)
        all_categories = (
            Transaction.INCOME_CATEGORIES + Transaction.EXPENSE_CATEGORIES
        )
        seen = set()
        unique_categories = []
        for key, label in all_categories:
            if key not in seen:
                seen.add(key)
                unique_categories.append((key, label))
        self.fields['category'].choices = [('', '---------')] + unique_categories
        self.fields['date'].initial = __import__('datetime').date.today


class ShiftForm(forms.Form):
    label      = forms.CharField(max_length=200, initial='Part time',
                    widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. Part time, Cafe shift'}))
    start_time = forms.TimeField(
                    widget=forms.TimeInput(attrs={'class': 'form-input', 'type': 'time'}))
    end_time   = forms.TimeField(
                    widget=forms.TimeInput(attrs={'class': 'form-input', 'type': 'time'}))
    color      = forms.CharField(max_length=7, initial='#6366f1',
                    widget=forms.HiddenInput())
    notes      = forms.CharField(required=False,
                    widget=forms.Textarea(attrs={'class': 'form-input', 'rows': 2, 'placeholder': 'Optional notes'}))
    dates      = forms.CharField(widget=forms.HiddenInput())


class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'date', 'time', 'location', 'notes']
        widgets = {
            'title':    forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. Doctor appointment'}),
            'date':     forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
            'time':     forms.TimeInput(attrs={'class': 'form-input', 'type': 'time'}),
            'location': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Optional location'}),
            'notes':    forms.Textarea(attrs={'class': 'form-input', 'rows': 3, 'placeholder': 'Optional notes'}),
        }


class TripForm(forms.ModelForm):
    class Meta:
        model = Trip
        fields = ['name', 'destination', 'start_date', 'end_date', 'budget', 'notes']
        widgets = {
            'name':        forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. Japan 2026'}),
            'destination': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. Tokyo, Japan'}),
            'start_date':  forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
            'end_date':    forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
            'budget':      forms.NumberInput(attrs={'class': 'form-input', 'placeholder': '0.00', 'step': '0.01', 'min': '0'}),
            'notes':       forms.Textarea(attrs={'class': 'form-input', 'rows': 3, 'placeholder': 'Optional notes'}),
        }


class TripActivityForm(forms.ModelForm):
    class Meta:
        model = TripActivity
        fields = ['day', 'activity', 'cost']
        widgets = {
            'day':      forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. Day 1 or 2026-08-01'}),
            'activity': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Activity description'}),
            'cost':     forms.NumberInput(attrs={'class': 'form-input', 'placeholder': '0.00', 'step': '0.01', 'min': '0'}),
        }


class TripBookingForm(forms.ModelForm):
    class Meta:
        model = TripBooking
        fields = ['type', 'name', 'check_in', 'check_out', 'confirmation_no', 'price', 'notes']
        widgets = {
            'type':            forms.Select(attrs={'class': 'form-input'}),
            'name':            forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. APA Hotel Shinjuku'}),
            'check_in':        forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
            'check_out':       forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
            'confirmation_no': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Confirmation / booking number'}),
            'price':           forms.NumberInput(attrs={'class': 'form-input', 'placeholder': '0.00', 'step': '0.01', 'min': '0'}),
            'notes':           forms.Textarea(attrs={'class': 'form-input', 'rows': 2, 'placeholder': 'Optional notes'}),
        }


class TripPlaceForm(forms.ModelForm):
    class Meta:
        model = TripPlace
        fields = ['name', 'notes', 'map_url']
        widgets = {
            'name':    forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. Senso-ji Temple'}),
            'notes':   forms.Textarea(attrs={'class': 'form-input', 'rows': 2, 'placeholder': 'Optional notes'}),
            'map_url': forms.URLInput(attrs={'class': 'form-input', 'placeholder': 'Google Maps URL (optional)'}),
        }


class TripTimetableForm(forms.ModelForm):
    class Meta:
        model = TripTimetable
        fields = ['date', 'start_time', 'end_time', 'title', 'location', 'notes', 'cost']
        widgets = {
            'date':       forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
            'start_time': forms.TimeInput(attrs={'class': 'form-input', 'type': 'time'}),
            'end_time':   forms.TimeInput(attrs={'class': 'form-input', 'type': 'time'}),
            'title':      forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. Depart Tokyo Station'}),
            'location':   forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. Shinjuku Station'}),
            'notes':      forms.Textarea(attrs={'class': 'form-input', 'rows': 2, 'placeholder': 'Optional notes'}),
            'cost':       forms.NumberInput(attrs={'class': 'form-input', 'placeholder': '0.00', 'step': '0.01', 'min': '0'}),
        }


class TripPhotoForm(forms.ModelForm):
    class Meta:
        model = TripPhoto
        fields = ['image', 'caption']
        widgets = {
            'image':   forms.ClearableFileInput(attrs={'class': 'form-input', 'accept': 'image/*'}),
            'caption': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Optional caption'}),
        }


class SavingsGoalForm(forms.ModelForm):
    class Meta:
        model = SavingsGoal
        fields = ['name', 'icon', 'target_amount', 'current_amount', 'deadline', 'notes']
        widgets = {
            'name':           forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. Japan Trip Fund'}),
            'icon':           forms.Select(attrs={'class': 'form-input'}),
            'target_amount':  forms.NumberInput(attrs={'class': 'form-input', 'placeholder': '0.00', 'step': '0.01', 'min': '0'}),
            'current_amount': forms.NumberInput(attrs={'class': 'form-input', 'placeholder': '0.00', 'step': '0.01', 'min': '0'}),
            'deadline':       forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
            'notes':          forms.Textarea(attrs={'class': 'form-input', 'rows': 2, 'placeholder': 'Optional notes'}),
        }


class SavingsGoalAddAmountForm(forms.Form):
    amount = forms.DecimalField(
        max_digits=10, decimal_places=2, min_value=0.01,
        widget=forms.NumberInput(attrs={'class': 'form-input', 'placeholder': '0.00', 'step': '0.01', 'min': '0.01'})
    )
