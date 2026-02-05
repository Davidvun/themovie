from django.contrib import admin
from .models import Category, Movie, Rating, Review, Watchlist, UserProfile


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ['title', 'release_year', 'duration', 'is_premium', 'views', 'featured', 'is_active', 'upload_date']
    list_filter = ['is_premium', 'featured', 'is_active', 'categories', 'release_year']
    search_fields = ['title', 'director', 'cast', 'description']
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ['categories']
    date_hierarchy = 'upload_date'
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'description', 'categories')
        }),
        ('Media Files', {
            'fields': ('video_url', 'video_file', 'thumbnail_url', 'thumbnail'),
            'description': 'Provide either URL or upload file. URL is recommended for large videos.'
        }),
        ('Details', {
            'fields': ('director', 'cast', 'release_year', 'duration')
        }),
        ('Monetization & Status', {
            'fields': ('is_premium', 'featured', 'is_active')
        }),
        ('Tracking', {
            'fields': ('uploaded_by', 'views'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ['movie', 'user', 'rating', 'created_at']
    list_filter = ['rating', 'created_at']
    search_fields = ['movie__title', 'user__username']
    date_hierarchy = 'created_at'


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['title', 'movie', 'user', 'created_at']
    list_filter = ['created_at']
    search_fields = ['title', 'content', 'movie__title', 'user__username']
    date_hierarchy = 'created_at'


@admin.register(Watchlist)
class WatchlistAdmin(admin.ModelAdmin):
    list_display = ['user', 'movie', 'added_at']
    list_filter = ['added_at']
    search_fields = ['user__username', 'movie__title']
    date_hierarchy = 'added_at'


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'is_premium', 'subscription_start', 'subscription_end']
    list_filter = ['is_premium']
    search_fields = ['user__username', 'user__email']
    
    fieldsets = (
        ('User', {
            'fields': ('user',)
        }),
        ('Subscription', {
            'fields': ('is_premium', 'subscription_start', 'subscription_end')
        }),
        ('Profile', {
            'fields': ('bio', 'avatar')
        }),
    )
