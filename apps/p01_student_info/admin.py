from django.contrib import admin
from .models import StudentRecord

@admin.register(StudentRecord)
class StudentRecordAdmin(admin.ModelAdmin):
    list_display = ('roll_no', 'name', 'email', 'course', 'semester', 'gpa', 'is_active')
    search_fields = ('name', 'roll_no', 'course')
    list_filter = ('course', 'semester', 'is_active')
