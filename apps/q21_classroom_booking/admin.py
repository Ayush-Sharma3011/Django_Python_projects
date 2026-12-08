from django.contrib import admin
from .models import Classroom, RoomBooking

@admin.register(Classroom)
class ClassroomAdmin(admin.ModelAdmin):
    list_display = ('room_number', 'building', 'seating_capacity', 'has_projector')

@admin.register(RoomBooking)
class RoomBookingAdmin(admin.ModelAdmin):
    list_display = ('classroom', 'user', 'booking_date', 'start_time', 'end_time', 'status')
