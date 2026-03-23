from django.db import models
from django.contrib.auth.models import User


class Transaction(models.Model):
    TYPE_CHOICES = [
        ('income', 'Income'),
        ('expense', 'Expense'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name='transactions')

    INCOME_CATEGORIES = [
        ('Salary', 'Salary'),
        ('Freelance', 'Freelance'),
        ('Investment', 'Investment'),
        ('Gift', 'Gift'),
        ('Refund', 'Refund'),
        ('Other', 'Other'),
    ]

    EXPENSE_CATEGORIES = [
        ('Food', 'Food'),
        ('Transport', 'Transport'),
        ('Housing', 'Housing'),
        ('Health', 'Health'),
        ('Entertainment', 'Entertainment'),
        ('Shopping', 'Shopping'),
        ('Education', 'Education'),
        ('Travel', 'Travel'),
        ('Utilities', 'Utilities'),
        ('Other', 'Other'),
    ]

    type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=50)
    description = models.CharField(max_length=255, blank=True)
    date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date', '-created_at']

    def __str__(self):
        return f"{self.type} - {self.category} - ${self.amount}"


class Shift(models.Model):
    user  = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name='shifts')
    label = models.CharField(max_length=200, default='Part time')
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    color = models.CharField(max_length=7, default='#6366f1')
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['date', 'start_time']

    def __str__(self):
        return f"{self.label} on {self.date} ({self.start_time}–{self.end_time})"


class Event(models.Model):
    user     = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name='events')
    title    = models.CharField(max_length=200)
    date     = models.DateField()
    time     = models.TimeField(null=True, blank=True)
    location = models.CharField(max_length=200, blank=True)
    notes    = models.TextField(blank=True)
    done     = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['date', 'time']

    def __str__(self):
        return f"{self.title} on {self.date}"


class Trip(models.Model):
    name        = models.CharField(max_length=200)
    destination = models.CharField(max_length=200)
    start_date  = models.DateField()
    end_date    = models.DateField()
    budget      = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    notes       = models.TextField(blank=True)
    created_at  = models.DateTimeField(auto_now_add=True)
    owner       = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True,
                                    related_name='owned_trips')
    members     = models.ManyToManyField(User, blank=True, related_name='shared_trips')
    is_shared   = models.BooleanField(default=False)

    class Meta:
        ordering = ['start_date']

    def __str__(self):
        return f"{self.name} -> {self.destination}"

    @property
    def total_planned_cost(self):
        return sum(a.cost for a in self.activities.all())

    @property
    def total_spent(self):
        return sum(a.cost for a in self.activities.filter(done=True))


class TripActivity(models.Model):
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name='activities')
    day = models.CharField(max_length=50)
    activity = models.CharField(max_length=255)
    cost = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    done = models.BooleanField(default=False)

    class Meta:
        ordering = ['day']

    def __str__(self):
        return f"{self.trip.name} - {self.day}: {self.activity}"


class TripBooking(models.Model):
    BOOKING_TYPES = [
        ('Hotel',       'Hotel'),
        ('Flight',      'Flight'),
        ('Car',         'Car Rental'),
        ('Restaurant',  'Restaurant'),
        ('Other',       'Other'),
    ]
    trip             = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name='bookings')
    type             = models.CharField(max_length=20, choices=BOOKING_TYPES)
    name             = models.CharField(max_length=200)
    check_in         = models.DateField(null=True, blank=True)
    check_out        = models.DateField(null=True, blank=True)
    confirmation_no  = models.CharField(max_length=100, blank=True)
    price            = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    notes            = models.TextField(blank=True)

    class Meta:
        ordering = ['check_in']

    def __str__(self):
        return f"{self.type}: {self.name}"


class TripPlace(models.Model):
    trip     = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name='places')
    name     = models.CharField(max_length=200)
    notes    = models.TextField(blank=True)
    map_url  = models.URLField(blank=True)
    done     = models.BooleanField(default=False)
    lat      = models.FloatField(null=True, blank=True)
    lng      = models.FloatField(null=True, blank=True)

    class Meta:
        ordering = ['done', 'name']

    def __str__(self):
        return f"{self.trip.name} - {self.name}"


class TripTimetable(models.Model):
    trip       = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name='timetable')
    date       = models.DateField()
    start_time = models.TimeField()
    end_time   = models.TimeField(null=True, blank=True)
    title      = models.CharField(max_length=200)
    location   = models.CharField(max_length=200, blank=True)
    notes      = models.TextField(blank=True)
    cost       = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    class Meta:
        ordering = ['date', 'start_time']

    def __str__(self):
        return f"{self.date} {self.start_time} — {self.title}"


class TripPhoto(models.Model):
    trip        = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name='photos')
    uploaded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='trip_photos')
    image       = models.ImageField(upload_to='trips/photos/')
    caption     = models.CharField(max_length=200, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-uploaded_at']

    def __str__(self):
        return f"Photo for {self.trip.name}"


class SavingsGoal(models.Model):
    ICON_CHOICES = [
        ('✈️',  'Travel'),
        ('🏠',  'House'),
        ('🚗',  'Car'),
        ('📱',  'Gadget'),
        ('👨‍👩‍👧', 'Family'),
        ('🎓',  'Education'),
        ('💍',  'Wedding'),
        ('🏖️', 'Vacation'),
        ('💻',  'Tech'),
        ('🎯',  'Other'),
    ]

    user           = models.ForeignKey(User, on_delete=models.CASCADE, related_name='savings_goals')
    name           = models.CharField(max_length=200)
    icon           = models.CharField(max_length=10, choices=ICON_CHOICES, default='🎯')
    target_amount  = models.DecimalField(max_digits=10, decimal_places=2)
    current_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    deadline       = models.DateField(null=True, blank=True)
    notes          = models.TextField(blank=True)
    created_at     = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['deadline', 'name']

    def __str__(self):
        return f"{self.name} — {self.current_amount}/{self.target_amount}"

    @property
    def percentage(self):
        if self.target_amount == 0:
            return 0
        return min(int((self.current_amount / self.target_amount) * 100), 100)

    @property
    def remaining(self):
        return max(self.target_amount - self.current_amount, 0)
