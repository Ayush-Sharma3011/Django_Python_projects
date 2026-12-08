from django.contrib import admin
from .models import MentorProfile, MentorAppointment

@admin.register(MentorProfile)
class MentorProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'department', 'office_hours')

@admin.register(MentorAppointment)
class MentorAppointmentAdmin(admin.ModelAdmin):
    list_display = ('student', 'mentor', 'appointment_date', 'time_slot', 'status')
