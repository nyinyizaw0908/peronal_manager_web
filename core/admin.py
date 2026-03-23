from django.contrib import admin
from .models import Transaction, Shift, Event, Trip

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ['user', 'type', 'category', 'amount', 'date']
    list_filter  = ['type', 'user']

@admin.register(Shift)
class ShiftAdmin(admin.ModelAdmin):
    list_display = ['user', 'label', 'date', 'start_time', 'end_time']
    list_filter  = ['user']

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ['user', 'title', 'date', 'done']
    list_filter  = ['user', 'done']

@admin.register(Trip)
class TripAdmin(admin.ModelAdmin):
    list_display = ['owner', 'name', 'destination', 'start_date']
    list_filter  = ['owner']
