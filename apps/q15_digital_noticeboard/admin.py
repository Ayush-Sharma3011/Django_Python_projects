from django.contrib import admin
from .models import NoticeCategory, Notice

@admin.register(NoticeCategory)
class NoticeCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'badge_color')

@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'posted_by', 'date_posted', 'is_urgent')
    list_filter = ('category', 'is_urgent')
