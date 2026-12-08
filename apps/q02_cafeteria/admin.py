from django.contrib import admin
from .models import MenuItem, Feedback

@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'is_available')
    list_filter = ('category', 'is_available')
    search_fields = ('name', 'description')

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('menu_item', 'user', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('menu_item__name', 'user__username', 'comments')
