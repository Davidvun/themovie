from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Movie, Review, Rating, UserProfile


class UserRegisterForm(UserCreationForm):
    """User registration form"""
    email = forms.EmailField(required=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


class MovieUploadForm(forms.ModelForm):
    """Form for uploading movies"""
    
    upload_method = forms.ChoiceField(
        choices=[('file', 'Upload File'), ('url', 'Use URL')],
        widget=forms.RadioSelect,
        initial='url',
        label='Upload Method'
    )
    
    class Meta:
        model = Movie
        fields = ['title', 'description', 'video_file', 'video_url', 'thumbnail', 'thumbnail_url',
                  'director', 'cast', 'release_year', 'duration', 'categories']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'cast': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Enter cast members separated by commas'}),
            'video_url': forms.URLInput(attrs={'placeholder': 'https://example.com/video.mp4'}),
            'thumbnail_url': forms.URLInput(attrs={'placeholder': 'https://example.com/thumbnail.jpg'}),
        }
        help_texts = {
            'title': 'Enter the movie title',
            'release_year': 'Year the movie was released',
            'duration': 'Movie duration in minutes',
            'video_url': 'Direct link to MP4 file, YouTube, Vimeo, or other video URL',
            'video_file': 'Or upload video file from your computer',
        }
    
    def clean(self):
        cleaned_data = super().clean()
        video_file = cleaned_data.get('video_file')
        video_url = cleaned_data.get('video_url')
        
        # At least one video source required
        if not video_file and not video_url:
            raise forms.ValidationError('Please provide either a video file or video URL.')
        
        return cleaned_data


class ReviewForm(forms.ModelForm):
    """Form for writing reviews"""
    class Meta:
        model = Review
        fields = ['title', 'content']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Review title'}),
            'content': forms.Textarea(attrs={'rows': 5, 'placeholder': 'Write your review here...'}),
        }


class RatingForm(forms.ModelForm):
    """Form for rating movies"""
    class Meta:
        model = Rating
        fields = ['rating']
        widgets = {
            'rating': forms.RadioSelect(choices=[(i, f'{i} Star{"s" if i != 1 else ""}') for i in range(1, 6)])
        }


class UserProfileForm(forms.ModelForm):
    """Form for editing user profile"""
    class Meta:
        model = UserProfile
        fields = ['bio', 'avatar']
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Tell us about yourself...'}),
        }


class SearchForm(forms.Form):
    """Search form"""
    query = forms.CharField(
        max_length=200,
        required=False,
        widget=forms.TextInput(attrs={
            'placeholder': 'Search movies...',
            'class': 'form-control'
        })
    )
    category = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
