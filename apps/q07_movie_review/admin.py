from django.contrib import admin
from .models import Film, Review

@admin.register(Film)
class FilmAdmin(admin.ModelAdmin):
    list_display = ('title', 'director', 'release_year', 'genre')
    search_fields = ('title', 'director')

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('film', 'user', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
