from django.contrib import admin
from .models import LaundryService, LaundryOrder

@admin.register(LaundryService)
class LaundryServiceAdmin(admin.ModelAdmin):
    list_display = ('service_name', 'price_per_kg', 'turnaround_hours')

@admin.register(LaundryOrder)
class LaundryOrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'service', 'weight_kg', 'status', 'order_date')
    list_filter = ('status',)
