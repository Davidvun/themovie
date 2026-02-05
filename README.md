# MovieStream - Django Movie Streaming Platform

A professional movie streaming platform built with Django, designed for monetization through Google AdSense and subscriptions.

## ⚠️ IMPORTANT LEGAL NOTICE

This platform is for streaming **LEGAL CONTENT ONLY**:
- Public domain movies (pre-1928 in US)
- Creative Commons licensed content
- Your own original content
- Properly licensed content

**DO NOT** stream copyrighted content without proper licenses. This will:
- Get you banned from Google AdSense
- Result in legal consequences
- Violate copyright laws

## Features

### Core Features
- ✅ User Authentication (Register, Login, Profile)
- ✅ **Movie Upload via URL or File Upload** (NEW!)
- ✅ Video Streaming (HTML5 player)
- ✅ **YouTube & Vimeo Embed Support** (NEW!)
- ✅ Categories & Genres
- ✅ Search Functionality
- ✅ Movie Ratings & Reviews
- ✅ Watchlist/Favorites
- ✅ Ad Placement Areas (AdSense Ready)

### Monetization Features
- ✅ Google AdSense integration points
- ✅ Premium Subscription system
- ✅ Free tier with ads
- ✅ Premium tier (ad-free)

### Admin Features
- ✅ Full admin dashboard
- ✅ Movie management
- ✅ User management
- ✅ Analytics ready

## Installation

### 1. Prerequisites
- Python 3.8 or higher
- pip package manager

### 2. Setup

```bash
# Clone or download this project
cd moviestream_project

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create database
python manage.py makemigrations
python manage.py migrate

# Create superuser (admin account)
python manage.py createsuperuser

# Run development server
python manage.py runserver
```

### 3. Access the Application

- **Main Site**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/

## Project Structure

```
moviestream_project/
├── moviestream/          # Main project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── movies/              # Movies app
│   ├── models.py       # Database models
│   ├── views.py        # View logic
│   ├── forms.py        # Forms
│   └── urls.py         # URL routing
├── templates/          # HTML templates
├── static/            # CSS, JS, images
├── media/             # User uploaded content
└── manage.py          # Django management script
```

## Adding Movies

### Method 1: Via URL (Recommended!) 🔗

**Best for:** Large files, YouTube/Vimeo videos, Archive.org content

1. Go to "Upload Movie" page
2. Select "Use URL" option
3. Paste video URL (direct link, YouTube embed, or Vimeo embed)
4. Paste thumbnail URL
5. Fill in movie details
6. Submit!

**Supported Sources:**
- Direct video links (.mp4, .webm, .mov)
- YouTube embeds (`youtube.com/embed/VIDEO_ID`)
- Vimeo embeds (`player.vimeo.com/video/VIDEO_ID`)
- Archive.org downloads
- Any public video URL

**Example URLs:**
```
Video: https://archive.org/download/night_of_the_living_dead_1968/night_of_the_living_dead_1968.mp4
Thumbnail: https://i.imgur.com/poster123.jpg
```

See **VIDEO_URL_GUIDE.md** for detailed instructions!

### Method 2: Via Admin Panel
1. Go to http://127.0.0.1:8000/admin/
2. Login with superuser credentials
3. Click "Movies" → "Add Movie"
4. Fill in details (use URL or upload file)
5. Save

### Method 3: File Upload
1. Register/Login as a user
2. Go to "Upload Movie" page
3. Select "Upload File" option
4. Choose video file from computer
5. Submit

**Note:** For production, always use URLs with external hosting (S3, Cloudflare, etc.) instead of local file uploads!

## Google AdSense Integration

### Setup Steps:

1. **Get Legal Content First**
   - Start with public domain movies
   - Or create your own content

2. **Apply for AdSense**
   - Go to google.com/adsense
   - Apply with your domain
   - Wait for approval (requires real domain, not localhost)

3. **Add Ad Code**
   - Open `templates/base.html`
   - Find the `<!-- AdSense Ad Slot -->` comments
   - Replace with your actual AdSense code

### Ad Placements
- Header Banner (728x90 or responsive)
- Sidebar Ads (300x250)
- In-content ads (responsive)
- Pre-roll video ads (coming soon)

## Monetization Strategy

### Option 1: Ads Only (Free Content)
- Display ads on all pages
- Higher ad density for non-logged-in users
- Best for high-traffic sites

### Option 2: Freemium Model
- Free tier: Limited content + ads
- Premium tier: All content, no ads, HD quality
- Monthly subscription ($4.99-$9.99)

### Option 3: Hybrid
- Free public domain content with ads
- Premium licensed content, subscription required
- Best of both worlds

## Content Sources (Legal)

### Public Domain
- Archive.org (Internet Archive)
- Public Domain Torrents
- Wikimedia Commons
- Pre-1928 films

### Creative Commons
- Vimeo CC section
- YouTube CC videos
- CC-licensed indie films

### Partnerships
- Contact indie filmmakers
- Film festivals
- Film schools

## Deployment

### For Production:

1. **Get a Domain & Hosting**
   - DigitalOcean, AWS, or Heroku
   - Point domain to your server

2. **Configure Settings**
   - Set `DEBUG = False`
   - Add your domain to `ALLOWED_HOSTS`
   - Configure database (PostgreSQL recommended)

3. **Set Up Static/Media Files**
   - Use AWS S3 or CDN for video files
   - Configure static file serving

4. **Security**
   - Use HTTPS (SSL certificate)
   - Set strong SECRET_KEY
   - Configure CORS if needed

## Scaling Tips

### Performance
- Use CDN for video delivery (Cloudflare, AWS CloudFront)
- Implement video transcoding (multiple qualities)
- Add caching (Redis/Memcached)
- Use pagination for movie lists

### Storage
- Store videos on S3/Cloud Storage (don't use local storage in production)
- Implement video compression
- Consider HLS/DASH for adaptive streaming

## Features to Add

- [ ] Video transcoding (multiple qualities)
- [ ] Continue watching functionality
- [ ] Recommended movies
- [ ] Social sharing
- [ ] Comments system
- [ ] Watch history
- [ ] Parental controls
- [ ] Multi-language subtitles

## Support

For issues or questions:
1. Check Django documentation: docs.djangoproject.com
2. Check AdSense policies: support.google.com/adsense

## License

This code is provided as-is for educational purposes. You are responsible for ensuring all content you stream is properly licensed.

---

**Remember**: Only stream content you have the legal right to distribute! 🎬
