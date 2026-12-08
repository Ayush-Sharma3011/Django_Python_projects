from django.contrib import admin
from .models import ResearcherProfile, Paper

@admin.register(ResearcherProfile)
class ResearcherProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'department', 'designation')

@admin.register(Paper)
class PaperAdmin(admin.ModelAdmin):
    list_display = ('title', 'researcher', 'journal_name', 'publication_year')
