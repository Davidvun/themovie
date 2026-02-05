# 🎬 MovieStream - Complete Django Streaming Platform

A professional, production-ready movie streaming platform built with Django, designed for monetization through Google AdSense and premium subscriptions.

## 📋 Project Overview

This is a **full-featured movie streaming platform** with:
- User authentication and profiles
- Video upload and streaming
- Categories and search functionality
- Ratings and reviews system
- Watchlist/favorites
- **Google AdSense integration ready**
- Premium subscription system
- Responsive design with Bootstrap 5
- Admin dashboard

## ⚠️ CRITICAL LEGAL NOTICE

**ONLY STREAM LEGAL CONTENT:**
- ✅ Public domain movies (pre-1928 in US)
- ✅ Creative Commons licensed content
- ✅ Your own original content
- ✅ Content you have proper licenses for

**DO NOT stream copyrighted content without permission!**
- ❌ Will get you banned from Google AdSense
- ❌ Could result in legal action
- ❌ Violates copyright laws

## 🚀 Quick Start

### Windows:
```batch
# Double-click quickstart.bat
# OR run in command prompt:
quickstart.bat
```

### Mac/Linux:
```bash
chmod +x quickstart.sh
./quickstart.sh
```

### Manual Setup:
```bash
# 1. Create virtual environment
python -m venv venv

# 2. Activate it
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Setup database
python manage.py makemigrations
python manage.py migrate

# 5. Create admin user
python manage.py createsuperuser

# 6. Run server
python manage.py runserver

# 7. Visit http://127.0.0.1:8000/
```

## 📁 Project Structure

```
moviestream_project/
├── moviestream/              # Main project settings
│   ├── settings.py          # Django configuration
│   ├── urls.py              # Main URL routing
│   └── wsgi.py              # WSGI config
├── movies/                   # Movies app
│   ├── models.py            # Database models
│   ├── views.py             # View logic
│   ├── forms.py             # Forms
│   ├── urls.py              # URL patterns
│   └── admin.py             # Admin configuration
├── templates/               # HTML templates
│   ├── base.html           # Base template with ad slots
│   └── movies/             # Movie-specific templates
├── static/                  # Static files
│   ├── css/                # Stylesheets
│   └── js/                 # JavaScript
├── media/                   # User uploads
│   ├── movies/             # Video files
│   └── thumbnails/         # Movie posters
├── manage.py               # Django CLI
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── DEPLOYMENT.md          # Deployment guide
└── quickstart.*           # Quick setup scripts
```

## 🎯 Features

### Core Features
✅ **User Management**
- Registration and login
- User profiles
- Password reset (email)

✅ **Movie Management**
- Upload movies with metadata
- Video streaming (HTML5 player)
- Thumbnail/poster images
- Categories and tags

✅ **Discovery**
- Search functionality
- Category browsing
- Featured movies section
- Similar movies recommendations

✅ **Engagement**
- 5-star rating system
- Reviews and comments
- Watchlist/favorites
- View tracking

✅ **Monetization**
- Google AdSense integration points
- Premium subscription system
- Free tier with ads
- Premium tier (ad-free)

### Admin Features
✅ Full Django admin panel
✅ Movie management
✅ User management
✅ Content moderation
✅ Analytics dashboard

## 💰 Monetization Strategy

### Phase 1: Free + Ads (Recommended Start)
1. Upload public domain content
2. Apply for Google AdSense
3. Get approved (requires real domain)
4. Add AdSense code to templates
5. Build audience

**Ad Placements Ready:**
- Header banner (728x90 or responsive)
- Sidebar ads (300x250)
- In-content ads
- Pre-movie ads (coming soon)

### Phase 2: Freemium Model
1. Keep free content with ads
2. Add premium subscription ($4.99-9.99/mo)
3. Premium benefits:
   - No ads
   - Exclusive content
   - HD quality
   - Early access

### Phase 3: Hybrid (Best Revenue)
- Free public domain + ads
- Premium licensed content
- Subscriptions
- Partnerships with filmmakers

## 📝 Adding Google AdSense

1. **Apply at** https://www.google.com/adsense
   - Need real domain (not localhost)
   - Legal content only
   - Takes 1-2 weeks for approval

2. **Get Ad Code** from AdSense dashboard

3. **Replace placeholders** in `templates/base.html`:

```html
<!-- Find: -->
<div class="ad-placeholder">
    Header Ad Space
</div>

<!-- Replace with your AdSense code: -->
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-XXXXXX"
     crossorigin="anonymous"></script>
<ins class="adsbygoogle"
     style="display:block"
     data-ad-client="ca-pub-XXXXXX"
     data-ad-slot="YYYYYY"
     data-ad-format="auto"></ins>
<script>
     (adsbygoogle = window.adsbygoogle || []).push({});
</script>
```

## 🎥 Adding Movies

### Via Admin Panel (Recommended)
1. Go to http://127.0.0.1:8000/admin/
2. Login with superuser credentials
3. Click "Movies" → "Add Movie"
4. Fill in:
   - Title
   - Description
   - Upload video file (MP4 recommended)
   - Upload thumbnail/poster
   - Director, cast
   - Year, duration
   - Categories
5. Save

### Via Upload Form
1. Register/login as user
2. Click "Upload" in navigation
3. Fill out form
4. Submit

## 🌐 Where to Find Legal Content

### Public Domain Sources:
- **Archive.org** (Internet Archive) - Thousands of classic films
- **Public Domain Torrents** - Curated collection
- **Wikimedia Commons** - Various media
- **Pre-1928 films** - Automatically public domain in US

### Creative Commons:
- **Vimeo CC** section
- **YouTube CC** videos
- **CC-licensed indie films**
- Film festivals

### Partnerships:
- Contact indie filmmakers
- Film schools
- Small production companies
- Offer revenue sharing

## 🚀 Deployment

See **DEPLOYMENT.md** for detailed production deployment guides for:
- DigitalOcean
- Heroku
- AWS EC2
- VPS servers

### Key Production Steps:
1. Get domain name
2. Get hosting (DigitalOcean, AWS, etc.)
3. Set DEBUG = False
4. Use PostgreSQL database
5. Setup SSL certificate (Let's Encrypt)
6. Use S3/CDN for videos (IMPORTANT!)
7. Configure environment variables
8. Setup automatic backups

## 🔧 Technology Stack

- **Backend**: Django 5.0
- **Database**: SQLite (dev), PostgreSQL (production)
- **Frontend**: Bootstrap 5, HTML5, CSS3
- **Video Player**: HTML5 native player
- **Forms**: Django Crispy Forms
- **Authentication**: Django built-in
- **Admin**: Django Admin
- **Deployment**: Gunicorn + Nginx

## 📊 Database Models

- **Movie** - Main movie data
- **Category** - Movie genres
- **Rating** - User ratings
- **Review** - User reviews
- **Watchlist** - User favorites
- **UserProfile** - Extended user data

## 🛡️ Security Features

✅ CSRF protection
✅ SQL injection protection
✅ XSS protection
✅ Password hashing
✅ User authentication
✅ Form validation
✅ File upload validation

## 📈 Scaling Tips

### Performance:
- Use CDN for videos (Cloudflare, AWS CloudFront)
- Implement Redis caching
- Use database query optimization
- Enable gzip compression
- Lazy load images

### Storage:
- **Never store videos locally in production!**
- Use AWS S3 or similar
- Implement video transcoding
- Multiple quality levels (360p, 720p, 1080p)

### Infrastructure:
- Load balancing
- Database replication
- Automated backups
- Monitoring (Sentry, NewRelic)

## 🆘 Troubleshooting

**Videos won't play:**
- Check file format (use MP4)
- Verify MEDIA_URL settings
- Check file permissions

**Can't upload videos:**
- Check max upload size in settings
- Verify media directory permissions
- Check disk space

**AdSense not showing:**
- Wait 24-48 hours after adding code
- Verify site approval
- Check console for errors
- Ensure sufficient traffic

**Slow performance:**
- Enable caching
- Use CDN for static/media files
- Optimize database queries
- Add indexes

## 📚 Additional Resources

- **Django Docs**: https://docs.djangoproject.com
- **AdSense Help**: https://support.google.com/adsense
- **Public Domain**: https://archive.org
- **CC Content**: https://creativecommons.org
- **Web Hosting**: https://digitalocean.com

## 🤝 Support

For questions or issues:
1. Check Django documentation
2. Check DEPLOYMENT.md
3. Review troubleshooting section
4. Google error messages
5. Stack Overflow

## ⚖️ Legal Requirements

Before going live, create:
- ✅ Terms of Service
- ✅ Privacy Policy
- ✅ DMCA Policy
- ✅ Cookie Policy
- ✅ Contact/Support page

## 🎯 Roadmap / Future Features

- [ ] Video transcoding (multiple qualities)
- [ ] Continue watching
- [ ] Personalized recommendations
- [ ] Social sharing
- [ ] Comments system
- [ ] Watch history
- [ ] Parental controls
- [ ] Multi-language subtitles
- [ ] Mobile apps (iOS/Android)
- [ ] Live streaming
- [ ] Payment integration (Stripe)
- [ ] Email notifications
- [ ] Advanced analytics

## 📄 License

This code is provided as-is for educational purposes. You are responsible for ensuring all content you stream is properly licensed.

---

## 🎬 Ready to Launch?

1. ✅ Setup complete
2. ✅ Upload legal content
3. ✅ Get AdSense approved
4. ✅ Deploy to production
5. ✅ Start earning!

**Remember: Only stream content you have the legal right to distribute!**

Good luck with your streaming platform! 🚀

---

Made with ❤️ for entrepreneurs and developers
