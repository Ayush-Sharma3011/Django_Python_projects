from django.contrib import admin
from .models import CommunityEvent, VolunteerSignup

@admin.register(CommunityEvent)
class CommunityEventAdmin(admin.ModelAdmin):
    list_display = ('title', 'event_date', 'location', 'required_volunteers')

@admin.register(VolunteerSignup)
class VolunteerSignupAdmin(admin.ModelAdmin):
    list_display = ('user', 'event', 'preferred_task', 'phone_number')
