from django.contrib import admin
from .models import SportsEquipment, MaintenanceCheck

@admin.register(SportsEquipment)
class SportsEquipmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'sport', 'quantity_total', 'quantity_available', 'condition')
    list_filter = ('sport', 'condition')

@admin.register(MaintenanceCheck)
class MaintenanceCheckAdmin(admin.ModelAdmin):
    list_display = ('equipment', 'check_date', 'performed_by', 'status')
    list_filter = ('status', 'check_date')
