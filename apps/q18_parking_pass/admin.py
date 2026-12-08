from django.contrib import admin
from .models import ParkingZone, ParkingPassRequest

@admin.register(ParkingZone)
class ParkingZoneAdmin(admin.ModelAdmin):
    list_display = ('zone_code', 'location_name', 'available_slots', 'total_slots')

@admin.register(ParkingPassRequest)
class ParkingPassRequestAdmin(admin.ModelAdmin):
    list_display = ('employee', 'zone', 'vehicle_number', 'vehicle_type', 'status')
