from django.contrib import admin
from .models import Destination, TravelPackage

@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ('name', 'country')

@admin.register(TravelPackage)
class TravelPackageAdmin(admin.ModelAdmin):
    list_display = ('title', 'destination', 'price', 'duration_days', 'departure_date', 'is_active')
    list_filter = ('destination', 'is_active')
