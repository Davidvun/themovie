from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Avg
from django.core.paginator import Paginator
from django.utils.text import slugify
from django.http import JsonResponse
from .models import Movie, Category, Review, Rating, Watchlist, UserProfile
from .forms import UserRegisterForm, MovieUploadForm, ReviewForm, RatingForm, UserProfileForm


def home(request):
    """Homepage with featured and recent movies"""
    featured_movies = Movie.objects.filter(is_active=True, featured=True)[:6]
    recent_movies = Movie.objects.filter(is_active=True).order_by('-upload_date')[:8]
    categories = Category.objects.all()[:10]
    
    context = {
        'featured_movies': featured_movies,
        'recent_movies': recent_movies,
        'categories': categories,
    }
    return render(request, 'movies/home.html', context)


def movie_list(request):
    """List all movies with pagination and filtering"""
    movies = Movie.objects.filter(is_active=True)
    
    # Filter by category
    category_slug = request.GET.get('category')
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        movies = movies.filter(categories=category)
    
    # Search
    query = request.GET.get('q')
    if query:
        movies = movies.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(director__icontains=query) |
            Q(cast__icontains=query)
        )
    
    # Pagination
    paginator = Paginator(movies, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    categories = Category.objects.all()
    
    context = {
        'page_obj': page_obj,
        'categories': categories,
        'current_category': category_slug,
        'search_query': query,
    }
    return render(request, 'movies/movie_list.html', context)


def movie_detail(request, slug):
    """Movie detail page with player"""
    movie = get_object_or_404(Movie, slug=slug, is_active=True)
    
    # Check if user can watch (premium content)
    can_watch = True
    if movie.is_premium:
        if request.user.is_authenticated:
            try:
                profile = request.user.profile
                can_watch = profile.is_subscription_active()
            except UserProfile.DoesNotExist:
                can_watch = False
        else:
            can_watch = False
    
    # Increment views
    movie.increment_views()
    
    # Get related data
    reviews = movie.reviews.all()[:10]
    average_rating = movie.ratings.aggregate(Avg('rating'))['rating__avg'] or 0
    user_rating = None
    in_watchlist = False
    
    if request.user.is_authenticated:
        user_rating = Rating.objects.filter(movie=movie, user=request.user).first()
        in_watchlist = Watchlist.objects.filter(movie=movie, user=request.user).exists()
    
    # Similar movies
    similar_movies = Movie.objects.filter(
        categories__in=movie.categories.all(),
        is_active=True
    ).exclude(id=movie.id).distinct()[:6]
    
    context = {
        'movie': movie,
        'can_watch': can_watch,
        'reviews': reviews,
        'average_rating': round(average_rating, 1),
        'user_rating': user_rating,
        'in_watchlist': in_watchlist,
        'similar_movies': similar_movies,
    }
    return render(request, 'movies/movie_detail.html', context)


@login_required
def movie_upload(request):
    """Upload new movie"""
    if request.method == 'POST':
        form = MovieUploadForm(request.POST, request.FILES)
        if form.is_valid():
            movie = form.save(commit=False)
            movie.uploaded_by = request.user
            
            # Auto-generate slug
            movie.slug = slugify(movie.title)
            
            # Ensure unique slug
            base_slug = movie.slug
            counter = 1
            while Movie.objects.filter(slug=movie.slug).exists():
                movie.slug = f"{base_slug}-{counter}"
                counter += 1
            
            movie.save()
            form.save_m2m()  # Save many-to-many relationships
            
            messages.success(request, 'Movie uploaded successfully!')
            return redirect('movie_detail', slug=movie.slug)
    else:
        form = MovieUploadForm()
    
    return render(request, 'movies/movie_upload.html', {'form': form})


@login_required
def add_review(request, slug):
    """Add review to a movie"""
    movie = get_object_or_404(Movie, slug=slug)
    
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.movie = movie
            review.user = request.user
            review.save()
            messages.success(request, 'Review added successfully!')
            return redirect('movie_detail', slug=slug)
    else:
        form = ReviewForm()
    
    return render(request, 'movies/add_review.html', {'form': form, 'movie': movie})


@login_required
def add_rating(request, slug):
    """Add or update rating for a movie"""
    movie = get_object_or_404(Movie, slug=slug)
    
    if request.method == 'POST':
        rating_value = request.POST.get('rating')
        if rating_value:
            rating_obj, created = Rating.objects.update_or_create(
                movie=movie,
                user=request.user,
                defaults={'rating': int(rating_value)}
            )
            messages.success(request, 'Rating updated!' if not created else 'Rating added!')
        return redirect('movie_detail', slug=slug)
    
    return redirect('movie_detail', slug=slug)


@login_required
def toggle_watchlist(request, slug):
    """Add or remove movie from watchlist"""
    movie = get_object_or_404(Movie, slug=slug)
    
    watchlist_item = Watchlist.objects.filter(movie=movie, user=request.user)
    
    if watchlist_item.exists():
        watchlist_item.delete()
        messages.info(request, 'Removed from watchlist')
    else:
        Watchlist.objects.create(movie=movie, user=request.user)
        messages.success(request, 'Added to watchlist')
    
    return redirect('movie_detail', slug=slug)


@login_required
def watchlist(request):
    """User's watchlist"""
    watchlist_items = Watchlist.objects.filter(user=request.user).select_related('movie')
    
    context = {
        'watchlist_items': watchlist_items,
    }
    return render(request, 'movies/watchlist.html', context)


@login_required
def profile(request):
    """User profile page"""
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    uploaded_movies = Movie.objects.filter(uploaded_by=request.user)
    
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')
    else:
        form = UserProfileForm(instance=profile)
    
    context = {
        'profile': profile,
        'form': form,
        'uploaded_movies': uploaded_movies,
    }
    return render(request, 'movies/profile.html', context)


def register(request):
    """User registration"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Create user profile
            UserProfile.objects.create(user=user)
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}! You can now log in.')
            return redirect('login')
    else:
        form = UserRegisterForm()
    
    return render(request, 'movies/register.html', {'form': form})


def user_login(request):
    """User login"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {username}!')
            next_url = request.GET.get('next', 'home')
            return redirect(next_url)
        else:
            messages.error(request, 'Invalid username or password')
    
    return render(request, 'movies/login.html')


def user_logout(request):
    """User logout"""
    logout(request)
    messages.info(request, 'You have been logged out')
    return redirect('home')


def category_list(request):
    """List all categories"""
    categories = Category.objects.all()
    return render(request, 'movies/category_list.html', {'categories': categories})


def search(request):
    """Search movies"""
    query = request.GET.get('q', '')
    movies = Movie.objects.filter(is_active=True)
    
    if query:
        movies = movies.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(director__icontains=query) |
            Q(cast__icontains=query)
        )
    
    paginator = Paginator(movies, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'query': query,
    }
    return render(request, 'movies/search.html', context)
