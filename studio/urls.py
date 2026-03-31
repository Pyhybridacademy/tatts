from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('book/', views.submit_booking, name='submit_booking'),

    # Auth
    path('auth/login/', views.auth_login, name='auth_login'),
    path('auth/logout/', views.auth_logout, name='auth_logout'),

    # Admin panel
    path('admin-panel/', views.admin_panel, name='admin_panel'),
    path('admin-panel/gallery/', views.admin_gallery, name='admin_gallery'),
    path('admin-panel/gallery/add/', views.admin_gallery_add, name='admin_gallery_add'),
    path('admin-panel/gallery/<int:pk>/edit/', views.admin_gallery_edit, name='admin_gallery_edit'),
    path('admin-panel/gallery/<int:pk>/delete/', views.admin_gallery_delete, name='admin_gallery_delete'),
    path('admin-panel/bookings/', views.admin_bookings, name='admin_bookings'),
    path('admin-panel/bookings/<int:pk>/update/', views.admin_booking_update, name='admin_booking_update'),
    path('admin-panel/artists/', views.admin_artists, name='admin_artists'),
    path('admin-panel/artists/add/', views.admin_artist_add, name='admin_artist_add'),
    path('admin-panel/artists/<int:pk>/edit/', views.admin_artist_edit, name='admin_artist_edit'),
    path('admin-panel/artists/<int:pk>/delete/', views.admin_artist_delete, name='admin_artist_delete'),
    path('admin-panel/settings/', views.admin_settings, name='admin_settings'),
]
