from django.contrib import admin
from .models import Movie, UserMovieData

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'director', 'category', 'year')
    list_filter = ('category', 'year')
    search_fields = ('title', 'director', 'cast')

@admin.register(UserMovieData)
class UserMovieDataAdmin(admin.ModelAdmin):
    list_display = ('user', 'movie', 'rating', 'is_favorite', 'watch_later')