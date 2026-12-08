from django.contrib import admin
from .models import Department, ManagedStudent

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'hod_name')
    search_fields = ('name', 'code', 'hod_name')

@admin.register(ManagedStudent)
class ManagedStudentAdmin(admin.ModelAdmin):
    list_display = ('roll_number', 'full_name', 'department', 'email', 'phone', 'admission_year')
    search_fields = ('roll_number', 'first_name', 'last_name', 'email')
    list_filter = ('department', 'admission_year')
