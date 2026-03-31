from django.db import models

class StudioSettings(models.Model):
    studio_name = models.CharField(max_length=200, default="INK & SOUL TATTOO")
    tagline = models.CharField(max_length=300, default="Where art meets skin. Permanent stories told in ink.")
    address = models.TextField(default="42 Artwork Avenue, Lagos Island, Lagos, Nigeria")
    phone = models.CharField(max_length=50, default="+234 801 234 5678")
    email = models.EmailField(default="hello@inkandsoul.com")
    instagram = models.CharField(max_length=200, blank=True, default="@inkandsoul")
    map_embed_url = models.TextField(blank=True, default="https://maps.google.com/maps?q=Lagos+Island&output=embed")
    booking_intro = models.TextField(default="Book your session with one of our master artists. We'll bring your vision to life.")

    class Meta:
        verbose_name = "Studio Settings"
        verbose_name_plural = "Studio Settings"

    def __str__(self):
        return self.studio_name

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def get_settings(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class Artist(models.Model):
    name = models.CharField(max_length=100)
    specialty = models.CharField(max_length=200)
    bio = models.TextField(blank=True)
    photo = models.ImageField(upload_to='artists/', blank=True, null=True)
    active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class GalleryItem(models.Model):
    STYLE_CHOICES = [
        ('traditional', 'Traditional'),
        ('realism', 'Realism'),
        ('blackwork', 'Blackwork'),
        ('geometric', 'Geometric'),
        ('watercolor', 'Watercolor'),
        ('japanese', 'Japanese'),
        ('tribal', 'Tribal'),
        ('fineline', 'Fine Line'),
        ('other', 'Other'),
    ]
    before_image = models.ImageField(upload_to='gallery/before/')
    after_image = models.ImageField(upload_to='gallery/after/')
    title = models.CharField(max_length=200)
    style = models.CharField(max_length=50, choices=STYLE_CHOICES, default='other')
    artist = models.ForeignKey(Artist, on_delete=models.SET_NULL, null=True, blank=True)
    description = models.TextField(blank=True)
    featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-featured', '-created_at']

    def __str__(self):
        return self.title


class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=50)
    artist = models.ForeignKey(Artist, on_delete=models.SET_NULL, null=True, blank=True)
    tattoo_style = models.CharField(max_length=100, blank=True)
    description = models.TextField()
    placement = models.CharField(max_length=200, blank=True)
    preferred_date = models.DateField()
    preferred_time = models.TimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.full_name} — {self.preferred_date}"
