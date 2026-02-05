# 🎥 Video URL Guide - How to Add Movies via Link

This guide explains how to add movies to your MovieStream platform using URLs instead of uploading files.

## Why Use URLs?

✅ **No file size limits** - Stream large HD videos without upload issues
✅ **Faster** - No waiting for uploads
✅ **Save storage** - Videos hosted elsewhere
✅ **Better performance** - Use CDN and external hosting
✅ **Professional** - Industry standard approach

## Supported Video Sources

### 1. Direct Video Links (.mp4, .webm, .mov)
Any direct link to a video file hosted online.

**Examples:**
```
https://archive.org/download/movie_name/movie.mp4
https://yourdomain.com/videos/movie.mp4
https://cdn.example.com/content/film.mp4
```

**How to get:**
- Upload video to AWS S3, Cloudflare R2, or any hosting
- Right-click on video → Copy video address
- Use Archive.org download links

### 2. YouTube Videos
Embed YouTube videos directly.

**Format:**
```
https://www.youtube.com/embed/VIDEO_ID
```

**How to get:**
1. Go to YouTube video
2. Click "Share" → "Embed"
3. Copy the URL from the iframe src
4. Example: `https://www.youtube.com/embed/dQw4w9WgXcQ`

**For public domain YouTube videos:**
- Search "Public Domain Movies" on YouTube
- Many channels host classic films legally

### 3. Vimeo Videos
Embed Vimeo videos.

**Format:**
```
https://player.vimeo.com/video/VIDEO_ID
```

**How to get:**
1. Go to Vimeo video
2. Click share icon
3. Copy embed URL
4. Example: `https://player.vimeo.com/video/123456789`

### 4. Archive.org (Internet Archive)
**Best source for public domain content!**

**How to get video URL:**
1. Go to https://archive.org
2. Search for a movie (e.g., "Night of the Living Dead 1968")
3. Click on the movie
4. Scroll down to "Download Options"
5. Right-click on MP4 format → Copy link address
6. Example: `https://archive.org/download/night_of_the_living_dead_1968/night_of_the_living_dead_1968.mp4`

**Popular Public Domain Collections:**
- https://archive.org/details/feature_films
- https://archive.org/details/SciFi_Horror_Movies
- https://archive.org/details/more_silent_films
- https://archive.org/details/classic_cartoons

### 5. Other Hosting Services

**Cloudflare Stream:**
- Professional video hosting
- Automatic transcoding
- Embed URLs provided

**Bunny.net:**
- CDN video hosting
- Direct video URLs
- Good pricing

**Wasabi/Backblaze:**
- S3-compatible storage
- Direct file URLs
- Cheaper than AWS

## Getting Thumbnail URLs

### Option 1: Image Hosting Services
Upload to:
- **Imgur**: https://imgur.com (free, direct links)
- **ImgBB**: https://imgbb.com (free, no registration)
- **Cloudinary**: https://cloudinary.com (free tier)
- **AWS S3**: Professional hosting

### Option 2: Direct Links
Upload to your own hosting and get direct link:
```
https://yourdomain.com/posters/movie-poster.jpg
```

### Option 3: Archive.org Thumbnails
Archive.org provides thumbnails:
```
https://archive.org/services/img/ITEM_ID
```

### Option 4: Movie Database APIs
For proper posters:
- **TMDB**: https://www.themoviedb.org
- **OMDB**: http://www.omdbapi.com
- Find movie, right-click poster, copy image address

## Step-by-Step: Adding a Movie via URL

### Example: "Night of the Living Dead" (Public Domain)

1. **Get Video URL:**
   ```
   https://archive.org/download/night_of_the_living_dead_1968/night_of_the_living_dead_1968.mp4
   ```

2. **Get Thumbnail URL:**
   - Find poster on Google Images
   - Upload to Imgur
   - Get URL: `https://i.imgur.com/abcd123.jpg`

3. **Go to Upload Page:**
   - Log into MovieStream
   - Click "Upload Movie"

4. **Select "Use URL" method**

5. **Fill in the form:**
   - **Video URL**: Paste the Archive.org link
   - **Thumbnail URL**: Paste the Imgur link
   - **Title**: Night of the Living Dead
   - **Description**: Classic 1968 zombie horror film
   - **Director**: George A. Romero
   - **Cast**: Duane Jones, Judith O'Dea
   - **Release Year**: 1968
   - **Duration**: 96
   - **Categories**: Horror

6. **Submit!**

## Testing Your URLs

Before submitting, test your URLs:

1. **Video URL:**
   - Paste URL in browser
   - Should play or download video
   - Check it's the right file

2. **Thumbnail URL:**
   - Paste URL in browser
   - Should show image
   - Check it's a direct link (ends in .jpg, .png, etc.)

## Common Issues & Solutions

### ❌ Video won't play
**Problem:** URL not direct link to video file
**Solution:** 
- YouTube: Use embed URL (`youtube.com/embed/...`)
- Direct files: Must end in .mp4, .webm, etc.
- Check URL works in browser

### ❌ Thumbnail not showing
**Problem:** URL not direct link to image
**Solution:**
- Must be direct image URL (ends in .jpg, .png)
- Not a webpage containing an image
- Try re-uploading to Imgur

### ❌ "This content is not available"
**Problem:** Video source blocks embedding
**Solution:**
- Use different hosting
- Upload to Archive.org
- Use Cloudflare Stream

### ❌ Slow loading
**Problem:** Poor video hosting
**Solution:**
- Use CDN (Cloudflare, Bunny.net)
- Compress video file
- Use streaming service

## Best Practices

### For Video URLs:
✅ Use MP4 format (best compatibility)
✅ Use CDN or fast hosting
✅ Test URL before submitting
✅ Use reasonable file sizes (under 2GB)
✅ Provide multiple qualities if possible

### For Thumbnail URLs:
✅ Use JPG or PNG format
✅ Recommended size: 300x450px (poster ratio)
✅ Keep file size under 500KB
✅ Use high-quality images
✅ Ensure image is legal to use

## Recommended Workflow

### For Public Domain Content:
1. Find movie on Archive.org
2. Get video URL from download section
3. Search movie name + "poster" on Google
4. Upload poster to Imgur → Get URL
5. Add to MovieStream with both URLs

### For Your Own Content:
1. Upload video to:
   - Cloudflare R2 (cheapest)
   - AWS S3 + CloudFront
   - Bunny.net Stream
2. Create thumbnail/poster
3. Upload thumbnail to same service
4. Get both URLs
5. Add to MovieStream

### For YouTube/Vimeo:
1. Find CC-licensed or public domain video
2. Get embed URL
3. Find or create thumbnail
4. Upload thumbnail to Imgur
5. Add to MovieStream

## Video Hosting Cost Comparison

| Service | Storage | Bandwidth | Cost |
|---------|---------|-----------|------|
| Archive.org | Unlimited | Unlimited | **FREE** |
| Cloudflare R2 | 10GB free | Unlimited | $0.015/GB |
| AWS S3 | - | 1GB free/mo | $0.023/GB + $0.09/GB bandwidth |
| Bunny.net | - | - | $0.01/GB storage + bandwidth |
| Backblaze B2 | 10GB free | 1GB free/day | $0.005/GB |

**Recommendation:** Start with Archive.org (free), upgrade to Cloudflare R2 as you grow.

## Legal Reminders

⚠️ **Only use URLs to content you have rights to:**
- Public domain movies ✅
- Creative Commons licensed ✅
- Your own content ✅
- Content you licensed ✅

❌ **Do not link to:**
- Pirated content
- Copyrighted movies without permission
- Content hosted illegally
- Other people's copyrighted work

## Examples of Legal Content with URLs

### Public Domain Movies on Archive.org:

1. **Night of the Living Dead (1968)**
   - Video: `https://archive.org/download/night_of_the_living_dead_1968/night_of_the_living_dead_1968.mp4`

2. **Plan 9 from Outer Space (1959)**
   - Video: `https://archive.org/download/Plan9FromOuterSpace_201611/Plan9FromOuterSpace.mp4`

3. **The Cabinet of Dr. Caligari (1920)**
   - Video: `https://archive.org/download/TheCabinetOfDr.Caligari_78/TheCabinetOfDr.Caligari.mp4`

4. **His Girl Friday (1940)**
   - Video: `https://archive.org/download/HisGirlFriday/HisGirlFriday_512kb.mp4`

5. **Metropolis (1927)**
   - Video: `https://archive.org/download/Metropolis-Restored/metropolis-1927.mp4`

## Need Help?

If you have issues with video URLs:
1. Check the video URL works in your browser
2. Ensure it's a direct link or embed URL
3. Verify the content is legal to use
4. Try a different hosting service
5. Check the troubleshooting section

---

**Pro Tip:** Archive.org is your best friend for legal, free, public domain movie hosting! 🎬
