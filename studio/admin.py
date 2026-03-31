from django.contrib import admin
from .models import StudioSettings, Artist, GalleryItem, Booking

admin.site.register(StudioSettings)
admin.site.register(Artist)
admin.site.register(GalleryItem)
admin.site.register(Booking)
