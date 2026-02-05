# MovieStream Deployment Guide

## Local Development Setup

### 1. Install Python Dependencies

```bash
# Navigate to project directory
cd moviestream_project

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

### 2. Database Setup

```bash
# Create database tables
python manage.py makemigrations
python manage.py migrate

# Create superuser (admin account)
python manage.py createsuperuser
```

### 3. Run Development Server

```bash
python manage.py runserver
```

Access at: http://127.0.0.1:8000/

---

## Adding Google AdSense

### Step 1: Get Approved for AdSense

1. Apply at https://www.google.com/adsense
2. Requirements:
   - Real domain (not localhost)
   - Legal content only
   - Original content
   - 6+ months old domain (preferred)

### Step 2: Get Ad Code

After approval:
1. Log into AdSense dashboard
2. Go to Ads → Ad units
3. Create new ad units:
   - Header: 728x90 Leaderboard or Responsive
   - Sidebar: 300x250 Medium Rectangle
   - In-content: Responsive

### Step 3: Add to Templates

Replace placeholders in `templates/base.html`:

```html
<!-- Replace this: -->
<div class="ad-placeholder">
    Header Ad Space
</div>

<!-- With your AdSense code: -->
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-XXXXXXXX"
     crossorigin="anonymous"></script>
<ins class="adsbygoogle"
     style="display:block"
     data-ad-client="ca-pub-XXXXXXXX"
     data-ad-slot="YYYYYYYYYY"
     data-ad-format="auto"></ins>
<script>
     (adsbygoogle = window.adsbygoogle || []).push({});
</script>
```

---

## Production Deployment

### Option 1: DigitalOcean

```bash
# 1. Create Droplet (Ubuntu 22.04)
# 2. SSH into server
ssh root@your-server-ip

# 3. Install dependencies
apt update
apt install python3-pip python3-venv nginx postgresql

# 4. Clone/upload your project
# 5. Setup virtual environment
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt gunicorn

# 6. Configure PostgreSQL
sudo -u postgres createdb moviestream
sudo -u postgres createuser moviestream_user

# 7. Update settings.py
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'moviestream',
        'USER': 'moviestream_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}

# 8. Collect static files
python manage.py collectstatic

# 9. Setup Gunicorn
gunicorn --bind 0.0.0.0:8000 moviestream.wsgi

# 10. Configure Nginx
# Create /etc/nginx/sites-available/moviestream

# 11. Setup SSL with Let's Encrypt
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d yourdomain.com
```

### Option 2: Heroku

```bash
# 1. Install Heroku CLI
# 2. Login
heroku login

# 3. Create app
heroku create your-app-name

# 4. Add PostgreSQL
heroku addons:create heroku-postgresql:hobby-dev

# 5. Create Procfile
echo "web: gunicorn moviestream.wsgi" > Procfile

# 6. Update requirements.txt
pip freeze > requirements.txt

# 7. Deploy
git add .
git commit -m "Deploy to Heroku"
git push heroku main

# 8. Run migrations
heroku run python manage.py migrate

# 9. Create superuser
heroku run python manage.py createsuperuser
```

### Option 3: AWS EC2

Similar to DigitalOcean but:
1. Launch EC2 instance
2. Configure security groups
3. Use S3 for media files
4. Use RDS for database
5. Use CloudFront for CDN

---

## Video Storage Solutions

### For Production - DO NOT store videos locally

#### Option 1: AWS S3 + CloudFront
```python
# Install
pip install boto3 django-storages

# settings.py
AWS_ACCESS_KEY_ID = 'your-key'
AWS_SECRET_ACCESS_KEY = 'your-secret'
AWS_STORAGE_BUCKET_NAME = 'your-bucket'
AWS_S3_CUSTOM_DOMAIN = f'{AWS_STORAGE_BUCKET_NAME}.s3.amazonaws.com'

DEFAULT_FILE_STORAGE = 'storages.backends.s3boto3.S3Boto3Storage'
MEDIA_URL = f'https://{AWS_S3_CUSTOM_DOMAIN}/'
```

#### Option 2: Cloudflare Stream
- Purpose-built for video
- Automatic transcoding
- Adaptive bitrate streaming

#### Option 3: Vimeo API
- Good for smaller scale
- Easy integration

---

## Optimization Tips

### 1. Video Transcoding
Install FFmpeg and create multiple quality versions:
```bash
# 720p version
ffmpeg -i input.mp4 -vf scale=1280:720 -c:v libx264 -crf 23 output_720p.mp4

# 480p version
ffmpeg -i input.mp4 -vf scale=854:480 -c:v libx264 -crf 23 output_480p.mp4
```

### 2. Caching
```python
# Install Redis
pip install django-redis

# settings.py
CACHES = {
    'default': {
        'BACKEND': 'django_redis.cache.RedisCache',
        'LOCATION': 'redis://127.0.0.1:6379/1',
    }
}
```

### 3. CDN for Static Files
- Use Cloudflare (free)
- Or AWS CloudFront
- Or DigitalOcean Spaces

---

## Security Checklist

- [ ] Set DEBUG = False
- [ ] Change SECRET_KEY
- [ ] Use HTTPS (SSL certificate)
- [ ] Set ALLOWED_HOSTS
- [ ] Use environment variables for secrets
- [ ] Enable CSRF protection
- [ ] Set up proper CORS headers
- [ ] Regular security updates
- [ ] Database backups
- [ ] Rate limiting on uploads

---

## Monetization Strategy

### Phase 1: Free Content + Ads
1. Upload public domain movies
2. Get AdSense approved
3. Build audience
4. Optimize ad placements

### Phase 2: Premium Content
1. Partner with indie filmmakers
2. Offer subscription tier
3. Remove ads for subscribers
4. Add exclusive content

### Phase 3: Scale
1. License more content
2. Expand features
3. Mobile apps
4. International expansion

---

## Legal Requirements

### Must Have:
1. Terms of Service
2. Privacy Policy
3. DMCA Takedown Policy
4. Cookie Policy (EU)
5. Age restrictions (if needed)

### Content Rules:
- Only stream content you have rights to
- Keep DMCA agent contact info
- Respond to takedown notices within 24 hours
- Document all content licenses

---

## Support & Resources

- Django Docs: https://docs.djangoproject.com
- AdSense Help: https://support.google.com/adsense
- Public Domain: https://archive.org
- Creative Commons: https://creativecommons.org

---

## Troubleshooting

### Videos won't play
- Check file format (MP4 works best)
- Ensure correct MIME type
- Check MEDIA_URL settings

### AdSense not showing
- Verify site is approved
- Check ad code syntax
- Wait 24-48 hours after adding code
- Ensure enough traffic

### Slow loading
- Enable caching
- Use CDN for videos
- Optimize images
- Enable gzip compression

---

**Good luck with your streaming platform! 🎬**
