from django.contrib import admin
from .models import DonationDrive, VolunteerRegistration

@admin.register(DonationDrive)
class DonationDriveAdmin(admin.ModelAdmin):
    list_display = ('title', 'location', 'drive_date', 'blood_group_needed', 'contact_phone')
    search_fields = ('title', 'location')

@admin.register(VolunteerRegistration)
class VolunteerRegistrationAdmin(admin.ModelAdmin):
    list_display = ('user', 'drive', 'blood_group', 'phone', 'is_first_time', 'registered_at')
    list_filter = ('blood_group', 'is_first_time')
