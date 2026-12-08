from django.contrib import admin
from .models import Course, CourseEnquiry

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('code', 'title', 'instructor', 'duration_weeks', 'fee')
    search_fields = ('code', 'title', 'instructor')

@admin.register(CourseEnquiry)
class CourseEnquiryAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'course', 'phone', 'submitted_at')
    list_filter = ('course', 'submitted_at')
