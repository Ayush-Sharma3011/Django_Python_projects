from django.contrib import admin
from .models import WorkoutEntry

@admin.register(WorkoutEntry)
class WorkoutEntryAdmin(admin.ModelAdmin):
    list_display = ('user', 'activity', 'duration_minutes', 'calories_burned', 'workout_date')
    list_filter = ('activity', 'workout_date')
