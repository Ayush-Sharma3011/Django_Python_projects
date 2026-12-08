from django.contrib import admin
from .models import ServiceProvider, ServiceAppointment

@admin.register(ServiceProvider)
class ServiceProviderAdmin(admin.ModelAdmin):
    list_display = ('name', 'service_type', 'phone', 'email', 'hourly_rate')
    search_fields = ('name', 'service_type')

@admin.register(ServiceAppointment)
class ServiceAppointmentAdmin(admin.ModelAdmin):
    list_display = ('user', 'provider', 'appointment_date', 'time_slot', 'status')
    list_filter = ('status', 'appointment_date')
