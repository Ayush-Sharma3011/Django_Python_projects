from django.contrib import admin
from .models import Workshop, Registration

@admin.register(Workshop)
class WorkshopAdmin(admin.ModelAdmin):
    list_display = ('title', 'speaker', 'date', 'venue', 'capacity')
    search_fields = ('title', 'speaker', 'venue')

@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ('confirmation_code', 'workshop', 'user', 'phone', 'registered_at')
    search_fields = ('confirmation_code', 'user__username', 'workshop__title')
