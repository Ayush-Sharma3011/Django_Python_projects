from django.contrib import admin
from .models import FoundItem, LostReport

@admin.register(FoundItem)
class FoundItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'location_found', 'date_found', 'is_claimed')
    list_filter = ('category', 'is_claimed', 'date_found')
    search_fields = ('title', 'location_found', 'description')

@admin.register(LostReport)
class LostReportAdmin(admin.ModelAdmin):
    list_display = ('item_name', 'user', 'category', 'date_lost', 'status')
    list_filter = ('category', 'status', 'date_lost')
    search_fields = ('item_name', 'user__username', 'description')
