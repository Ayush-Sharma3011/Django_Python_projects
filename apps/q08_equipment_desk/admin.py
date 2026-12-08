from django.contrib import admin
from .models import Equipment, BorrowRequest

@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'serial_number', 'category', 'is_available')
    search_fields = ('name', 'serial_number')

@admin.register(BorrowRequest)
class BorrowRequestAdmin(admin.ModelAdmin):
    list_display = ('user', 'equipment', 'borrow_date', 'return_date', 'status')
    list_filter = ('status', 'borrow_date')
