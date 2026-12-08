from django.contrib import admin
from .models import VocabularyEntry

@admin.register(VocabularyEntry)
class VocabularyEntryAdmin(admin.ModelAdmin):
    list_display = ('word', 'part_of_speech', 'level', 'user', 'date_added')
