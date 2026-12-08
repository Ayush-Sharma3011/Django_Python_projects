from django.contrib import admin
from .models import Club, Activity, ActivityRegistration

@admin.register(Club)
class ClubAdmin(admin.ModelAdmin):
    list_display = ('name', 'coordinator_name', 'email')

@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = ('title', 'club', 'activity_date', 'venue', 'max_participants')

@admin.register(ActivityRegistration)
class ActivityRegistrationAdmin(admin.ModelAdmin):
    list_display = ('user', 'activity', 'status', 'registered_at')
