from django.contrib import admin
from .models import RegistrationSubmission

@admin.register(RegistrationSubmission)
class RegistrationSubmissionAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'age', 'course', 'submitted_at')
    search_fields = ('name', 'email', 'course')
    list_filter = ('course', 'submitted_at')
