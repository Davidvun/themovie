from django.urls import path
from . import views

urlpatterns = [
    # Home and browsing
    path('', views.home, name='home'),
    path('movies/', views.movie_list, name='movie_list'),
    path('movie/<slug:slug>/', views.movie_detail, name='movie_detail'),
    path('categories/', views.category_list, name='category_list'),
    path('search/', views.search, name='search'),
    
    # User actions
    path('upload/', views.movie_upload, name='movie_upload'),
    path('movie/<slug:slug>/review/', views.add_review, name='add_review'),
    path('movie/<slug:slug>/rate/', views.add_rating, name='add_rating'),
    path('movie/<slug:slug>/watchlist/', views.toggle_watchlist, name='toggle_watchlist'),
    path('watchlist/', views.watchlist, name='watchlist'),
    
    # Authentication
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('profile/', views.profile, name='profile'),
]
