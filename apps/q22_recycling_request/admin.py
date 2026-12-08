from django.contrib import admin
from .models import CollectionSchedule, PickupRequest

@admin.register(CollectionSchedule)
class CollectionScheduleAdmin(admin.ModelAdmin):
    list_display = ('area_name', 'collection_day', 'waste_type')

@admin.register(PickupRequest)
class PickupRequestAdmin(admin.ModelAdmin):
    list_display = ('resident', 'schedule', 'pickup_address', 'requested_date', 'status')
