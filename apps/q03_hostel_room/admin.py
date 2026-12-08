from django.contrib import admin
from .models import RoomType, RoomRequest

@admin.register(RoomType)
class RoomTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'capacity', 'fee_per_semester', 'is_available')
    list_filter = ('capacity', 'is_available')
    search_fields = ('name', 'description')

@admin.register(RoomRequest)
class RoomRequestAdmin(admin.ModelAdmin):
    list_display = ('id', 'student', 'room_type', 'semester', 'status', 'request_date')
    list_filter = ('status', 'semester', 'request_date')
    search_fields = ('student__username', 'student_roll', 'room_type__name')
