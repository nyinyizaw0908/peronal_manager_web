from django.urls import path
from . import views

urlpatterns = [
    # Auth
    path('login/',           views.auth_login,            name='login'),
    path('logout/',          views.auth_logout,           name='logout'),
    path('register/',        views.auth_register,         name='register'),
    path('profile/',         views.profile,               name='profile'),
    path('profile/password/', views.profile_change_password, name='profile_change_password'),

    # Dashboard
    path('', views.dashboard, name='dashboard'),

    # Money
    path('money/',                 views.money_list,   name='money_list'),
    path('money/add/',             views.money_add,    name='money_add'),
    path('money/<int:pk>/edit/',   views.money_edit,   name='money_edit'),
    path('money/<int:pk>/delete/', views.money_delete, name='money_delete'),
    path('money/transactions/',    views.money_transactions, name='money_transactions'),

    # Savings Goals
    path('money/goals/add/',                  views.savings_goal_add,        name='savings_goal_add'),
    path('money/goals/<int:pk>/edit/',        views.savings_goal_edit,       name='savings_goal_edit'),
    path('money/goals/<int:pk>/delete/',      views.savings_goal_delete,     name='savings_goal_delete'),
    path('money/goals/<int:pk>/add-amount/',  views.savings_goal_add_amount, name='savings_goal_add_amount'),

    # Schedule — Calendar
    path('schedule/',                          views.schedule_calendar,    name='schedule_calendar'),
    path('schedule/shift/add/',                views.schedule_shift_add,   name='schedule_shift_add'),
    path('schedule/shift/<int:pk>/edit/',      views.schedule_shift_edit,  name='schedule_shift_edit'),
    path('schedule/shift/<int:pk>/delete/',    views.schedule_shift_delete,name='schedule_shift_delete'),

    # Events
    path('events/',                  views.events_list,   name='events_list'),
    path('events/add/',              views.events_add,    name='events_add'),
    path('events/<int:pk>/edit/',    views.events_edit,   name='events_edit'),
    path('events/<int:pk>/toggle/',  views.events_toggle, name='events_toggle'),
    path('events/<int:pk>/delete/',  views.events_delete, name='events_delete'),

    # Trips
    path('trips/',                           views.trips_list,            name='trips_list'),
    path('trips/add/',                       views.trips_add,             name='trips_add'),
    path('trips/<int:pk>/',                  views.trips_detail,          name='trips_detail'),
    path('trips/<int:pk>/delete/',           views.trips_delete,          name='trips_delete'),
    path('trips/activity/<int:pk>/toggle/',  views.trips_toggle_activity, name='trips_toggle_activity'),
    path('trips/activity/<int:pk>/delete/',  views.trips_delete_activity, name='trips_delete_activity'),
    # Bookings
    path('trips/<int:pk>/booking/add/',      views.trips_add_booking,    name='trips_add_booking'),
    path('trips/booking/<int:pk>/delete/',   views.trips_delete_booking, name='trips_delete_booking'),
    # Places
    path('trips/<int:pk>/place/add/',        views.trips_add_place,      name='trips_add_place'),
    path('trips/place/<int:pk>/toggle/',     views.trips_toggle_place,   name='trips_toggle_place'),
    path('trips/place/<int:pk>/delete/',     views.trips_delete_place,   name='trips_delete_place'),
    # Photos
    path('trips/<int:pk>/photos/',           views.trips_photos,         name='trips_photos'),
    path('trips/<int:pk>/photo/add/',        views.trips_add_photo,      name='trips_add_photo'),
    path('trips/photo/<int:pk>/delete/',     views.trips_delete_photo,   name='trips_delete_photo'),
    # Members
    path('trips/<int:pk>/member/add/',              views.trips_add_member,    name='trips_add_member'),
    path('trips/<int:pk>/member/<int:user_pk>/remove/', views.trips_remove_member, name='trips_remove_member'),
    # Join & Share
    path('trips/<int:pk>/join/',         views.trips_join,         name='trips_join'),
    path('trips/<int:pk>/leave/',        views.trips_leave,        name='trips_leave'),
    path('trips/<int:pk>/toggle-share/', views.trips_toggle_share, name='trips_toggle_share'),
    # Timetable
    path('trips/<int:pk>/timetable/add/',        views.trips_add_timetable,    name='trips_add_timetable'),
    path('trips/timetable/<int:pk>/edit/',       views.trips_edit_timetable,   name='trips_edit_timetable'),
    path('trips/timetable/<int:pk>/delete/',     views.trips_delete_timetable, name='trips_delete_timetable'),
]
