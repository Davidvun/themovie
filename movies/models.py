from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone


class Category(models.Model):
    """Movie categories/genres"""
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    
    class Meta:
        verbose_name_plural = "Categories"
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Movie(models.Model):
    """Main movie model"""
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    description = models.TextField()
    
    # Video and thumbnail
    video_file = models.FileField(upload_to='movies/', blank=True, null=True, help_text="Upload video file (optional if using URL)")
    video_url = models.URLField(max_length=500, blank=True, help_text="Or paste video URL (YouTube, Vimeo, direct link)")
    thumbnail = models.ImageField(upload_to='thumbnails/', blank=True, null=True, help_text="Movie thumbnail/poster (optional)")
    thumbnail_url = models.URLField(max_length=500, blank=True, help_text="Or paste thumbnail URL")
    
    # Metadata
    director = models.CharField(max_length=200, blank=True)
    cast = models.TextField(blank=True, help_text="Comma-separated actor names")
    release_year = models.IntegerField(validators=[MinValueValidator(1800), MaxValueValidator(2100)])
    duration = models.IntegerField(help_text="Duration in minutes")
    
    # Categories
    categories = models.ManyToManyField(Category, related_name='movies')
    
    # Monetization
    is_premium = models.BooleanField(default=False, help_text="Premium content requires subscription")
    
    # Tracking
    uploaded_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='uploaded_movies')
    upload_date = models.DateTimeField(default=timezone.now)
    views = models.IntegerField(default=0)
    
    # Status
    is_active = models.BooleanField(default=True)
    featured = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-upload_date']
    
    def __str__(self):
        return self.title
    
    def average_rating(self):
        """Calculate average rating"""
        ratings = self.ratings.all()
        if ratings:
            return sum([r.rating for r in ratings]) / len(ratings)
        return 0
    
    def increment_views(self):
        """Increment view count"""
        self.views += 1
        self.save(update_fields=['views'])
    
    def get_video_source(self):
        """Get video source - prioritize URL over file"""
        if self.video_url:
            return self.video_url
        elif self.video_file:
            return self.video_file.url
        return None
    
    def get_thumbnail_source(self):
        """Get thumbnail source - prioritize URL over file"""
        if self.thumbnail_url:
            return self.thumbnail_url
        elif self.thumbnail:
            return self.thumbnail.url
        return None


class Rating(models.Model):
    """Movie ratings"""
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='ratings')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['movie', 'user']
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.username} rated {self.movie.title}: {self.rating}/5"


class Review(models.Model):
    """Movie reviews/comments"""
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Review by {self.user.username} on {self.movie.title}"


class Watchlist(models.Model):
    """User watchlist/favorites"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='watchlist')
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    added_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['user', 'movie']
        ordering = ['-added_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.movie.title}"


class UserProfile(models.Model):
    """Extended user profile"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    is_premium = models.BooleanField(default=False)
    subscription_start = models.DateTimeField(null=True, blank=True)
    subscription_end = models.DateTimeField(null=True, blank=True)
    bio = models.TextField(blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True)
    
    def __str__(self):
        return f"{self.user.username}'s Profile"
    
    def is_subscription_active(self):
        """Check if premium subscription is active"""
        if not self.is_premium or not self.subscription_end:
            return False
        return timezone.now() < self.subscription_end
