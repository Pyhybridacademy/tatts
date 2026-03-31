from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.core.paginator import Paginator
import json

from .models import StudioSettings, Artist, GalleryItem, Booking


def home(request):
    settings = StudioSettings.get_settings()
    gallery = GalleryItem.objects.filter(before_image__isnull=False, after_image__isnull=False)[:12]
    artists = Artist.objects.filter(active=True)
    return render(request, 'studio/home.html', {
        'settings': settings,
        'gallery': gallery,
        'artists': artists,
    })


@require_POST
def submit_booking(request):
    data = request.POST
    try:
        artist_id = data.get('artist')
        artist = Artist.objects.get(pk=artist_id) if artist_id else None
        booking = Booking.objects.create(
            full_name=data.get('full_name', ''),
            email=data.get('email', ''),
            phone=data.get('phone', ''),
            artist=artist,
            tattoo_style=data.get('tattoo_style', ''),
            description=data.get('description', ''),
            placement=data.get('placement', ''),
            preferred_date=data.get('preferred_date'),
            preferred_time=data.get('preferred_time'),
        )
        return JsonResponse({'success': True, 'message': "Booking received! We'll contact you shortly."})
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)}, status=400)


def auth_login(request):
    if request.user.is_authenticated:
        return redirect('admin_panel')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user and user.is_staff:
            login(request, user)
            return redirect('admin_panel')
        else:
            messages.error(request, 'Invalid credentials or insufficient permissions.')
    return render(request, 'studio/auth_login.html')


def auth_logout(request):
    logout(request)
    return redirect('auth_login')


@login_required
def admin_panel(request):
    settings = StudioSettings.get_settings()
    bookings = Booking.objects.all()[:10]
    gallery_count = GalleryItem.objects.count()
    artists_count = Artist.objects.filter(active=True).count()
    pending_bookings = Booking.objects.filter(status='pending').count()
    total_bookings = Booking.objects.count()
    return render(request, 'studio/admin_panel.html', {
        'settings': settings,
        'bookings': bookings,
        'gallery_count': gallery_count,
        'artists_count': artists_count,
        'pending_bookings': pending_bookings,
        'total_bookings': total_bookings,
    })


@login_required
def admin_gallery(request):
    items = GalleryItem.objects.all()
    return render(request, 'studio/admin_gallery.html', {'items': items})


@login_required
def admin_gallery_add(request):
    artists = Artist.objects.filter(active=True)
    if request.method == 'POST':
        try:
            artist_id = request.POST.get('artist')
            artist = Artist.objects.get(pk=artist_id) if artist_id else None
            item = GalleryItem(
                title=request.POST.get('title'),
                style=request.POST.get('style', 'other'),
                artist=artist,
                description=request.POST.get('description', ''),
                featured=request.POST.get('featured') == 'on',
            )
            if 'before_image' in request.FILES:
                item.before_image = request.FILES['before_image']
            if 'after_image' in request.FILES:
                item.after_image = request.FILES['after_image']
            item.save()
            messages.success(request, 'Gallery item added successfully.')
            return redirect('admin_gallery')
        except Exception as e:
            messages.error(request, f'Error: {e}')
    return render(request, 'studio/admin_gallery_form.html', {'artists': artists, 'item': None})


@login_required
def admin_gallery_edit(request, pk):
    item = get_object_or_404(GalleryItem, pk=pk)
    artists = Artist.objects.filter(active=True)
    if request.method == 'POST':
        try:
            artist_id = request.POST.get('artist')
            item.artist = Artist.objects.get(pk=artist_id) if artist_id else None
            item.title = request.POST.get('title')
            item.style = request.POST.get('style', 'other')
            item.description = request.POST.get('description', '')
            item.featured = request.POST.get('featured') == 'on'
            if 'before_image' in request.FILES:
                item.before_image = request.FILES['before_image']
            if 'after_image' in request.FILES:
                item.after_image = request.FILES['after_image']
            item.save()
            messages.success(request, 'Gallery item updated.')
            return redirect('admin_gallery')
        except Exception as e:
            messages.error(request, f'Error: {e}')
    return render(request, 'studio/admin_gallery_form.html', {'artists': artists, 'item': item})


@login_required
def admin_gallery_delete(request, pk):
    item = get_object_or_404(GalleryItem, pk=pk)
    if request.method == 'POST':
        item.delete()
        messages.success(request, 'Gallery item deleted.')
    return redirect('admin_gallery')


@login_required
def admin_bookings(request):
    status_filter = request.GET.get('status', '')
    bookings = Booking.objects.all()
    if status_filter:
        bookings = bookings.filter(status=status_filter)
    paginator = Paginator(bookings, 20)
    page = paginator.get_page(request.GET.get('page'))
    return render(request, 'studio/admin_bookings.html', {
        'bookings': page,
        'status_filter': status_filter,
        'status_choices': Booking.STATUS_CHOICES,
    })


@login_required
def admin_booking_update(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    if request.method == 'POST':
        booking.status = request.POST.get('status', booking.status)
        booking.notes = request.POST.get('notes', booking.notes)
        booking.save()
        messages.success(request, 'Booking updated.')
    return redirect('admin_bookings')


@login_required
def admin_artists(request):
    artists = Artist.objects.all()
    return render(request, 'studio/admin_artists.html', {'artists': artists})


@login_required
def admin_artist_add(request):
    if request.method == 'POST':
        artist = Artist(
            name=request.POST.get('name'),
            specialty=request.POST.get('specialty'),
            bio=request.POST.get('bio', ''),
            active=request.POST.get('active') == 'on',
            order=int(request.POST.get('order', 0)),
        )
        if 'photo' in request.FILES:
            artist.photo = request.FILES['photo']
        artist.save()
        messages.success(request, 'Artist added.')
        return redirect('admin_artists')
    return render(request, 'studio/admin_artist_form.html', {'artist': None})


@login_required
def admin_artist_edit(request, pk):
    artist = get_object_or_404(Artist, pk=pk)
    if request.method == 'POST':
        artist.name = request.POST.get('name')
        artist.specialty = request.POST.get('specialty')
        artist.bio = request.POST.get('bio', '')
        artist.active = request.POST.get('active') == 'on'
        artist.order = int(request.POST.get('order', 0))
        if 'photo' in request.FILES:
            artist.photo = request.FILES['photo']
        artist.save()
        messages.success(request, 'Artist updated.')
        return redirect('admin_artists')
    return render(request, 'studio/admin_artist_form.html', {'artist': artist})


@login_required
def admin_artist_delete(request, pk):
    artist = get_object_or_404(Artist, pk=pk)
    if request.method == 'POST':
        artist.delete()
        messages.success(request, 'Artist deleted.')
    return redirect('admin_artists')


@login_required
def admin_settings(request):
    settings = StudioSettings.get_settings()
    if request.method == 'POST':
        settings.studio_name = request.POST.get('studio_name', settings.studio_name)
        settings.tagline = request.POST.get('tagline', settings.tagline)
        settings.address = request.POST.get('address', settings.address)
        settings.phone = request.POST.get('phone', settings.phone)
        settings.email = request.POST.get('email', settings.email)
        settings.instagram = request.POST.get('instagram', settings.instagram)
        settings.map_embed_url = request.POST.get('map_embed_url', settings.map_embed_url)
        settings.booking_intro = request.POST.get('booking_intro', settings.booking_intro)
        settings.save()
        messages.success(request, 'Settings saved.')
        return redirect('admin_settings')
    return render(request, 'studio/admin_settings.html', {'settings': settings})
