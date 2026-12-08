from django.contrib import admin
from .models import ArtistProfile, Artwork

@admin.register(ArtistProfile)
class ArtistProfileAdmin(admin.ModelAdmin):
    list_display = ('name', 'country')

@admin.register(Artwork)
class ArtworkAdmin(admin.ModelAdmin):
    list_display = ('title', 'artist', 'price', 'is_approved')
    list_filter = ('is_approved',)
