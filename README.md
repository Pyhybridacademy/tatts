# INK & SOUL — Tattoo Studio Web Platform

A slick one-page tattoo business site with a drag-to-compare before/after gallery, booking modal, location modal, and a full custom admin panel.

## Stack
- **Django 4.2** — backend framework
- **Tailwind CSS** (CDN) — styling
- **Vanilla JS** — slider interaction & modal system
- **SQLite** — database (zero config)
- **Pillow** — image handling

---

## Quick Start

```bash
bash start.sh
```

That's it. One command handles everything:
- Creates a virtual environment
- Installs dependencies
- Runs migrations
- Creates an admin user
- Starts the dev server

### Access
| URL | Description |
|-----|-------------|
| http://127.0.0.1:8000 | Public site |
| http://127.0.0.1:8000/auth/login | Admin login |

**Admin credentials:**
- Username: `admin`
- Password: `admin123`

> ⚠️ Change the password before going live!

---

## Admin Panel Features

### Dashboard
- Stats overview: gallery items, active artists, pending/total bookings
- Recent bookings at a glance
- Quick-add shortcuts

### Gallery
- Add before & after photos for the drag-compare slider
- Tag by style (Realism, Blackwork, Japanese, etc.)
- Assign to an artist
- Mark items as featured

### Artists
- Add/edit/remove team members
- Profile photo upload
- Set display order
- Toggle active/inactive

### Bookings
- View all client booking requests
- Filter by status (Pending / Confirmed / Completed / Cancelled)
- Update status and add internal notes

### Settings
- Studio name, tagline, contact info
- Google Maps embed URL
- Booking form intro text
- Instagram handle

---

## Project Structure

```
inkstudio/
├── manage.py
├── requirements.txt
├── start.sh                  ← Run this!
├── inkstudio/
│   ├── settings.py
│   └── urls.py
└── studio/
    ├── models.py             ← StudioSettings, Artist, GalleryItem, Booking
    ├── views.py              ← All views
    ├── urls.py               ← URL routing
    ├── templates/studio/
    │   ├── home.html         ← Public one-page site
    │   ├── auth_login.html   ← Admin login page
    │   ├── admin_base.html   ← Sidebar layout
    │   ├── admin_panel.html  ← Dashboard
    │   ├── admin_gallery.html
    │   ├── admin_gallery_form.html
    │   ├── admin_bookings.html
    │   ├── admin_artists.html
    │   ├── admin_artist_form.html
    │   └── admin_settings.html
    └── static/studio/        ← Static assets (if any)
```

---

## Production Notes

Before deploying:
1. Change `SECRET_KEY` in `settings.py`
2. Set `DEBUG = False`
3. Set `ALLOWED_HOSTS` to your domain
4. Configure a proper database (PostgreSQL recommended)
5. Set up static file serving (whitenoise or nginx)
6. Change the admin password
