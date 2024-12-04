# Write your models here

#models.py
from django.db import models
from django.template.defaultfilters import slugify
from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator
from datetime import date, timedelta
from django.contrib.auth.models import AbstractUser, Group, Permission

#Model for Songs
class Songs(models.Model):
    title = models.CharField(max_length=64, unique=True)
    length = models.PositiveIntegerField(validators=[MinValueValidator(10)])

    def __str__(self):
        return self.title

# Model for Albums
class Albums(models.Model):

    FORMAT_CHOICES =[ ('DD', 'Digital Download'),
                      ('CD', 'CD'),
                      ('VL', 'Vinyl'),
                      ]

    def validate_release_date(value):
        if value > date.today() + timedelta(days=3*365):
            raise ValidationError('Release date cannot be more than three years in the future.')

    cover_image = models.ImageField(upload_to='media',blank=True, null=True, default='no_cover.jpg')
    title = models.CharField(max_length=64, unique=True) #Title of the album
    description = models.TextField(blank=True, null=True) # Description of the album
    artist = models.CharField(max_length=100,null=False, blank=False) # Artist of the album
    price = models.DecimalField(max_digits=5, decimal_places=2, validators = [MinValueValidator(0.00), MaxValueValidator(999.99)])
    format = models.CharField(max_length=2, choices=FORMAT_CHOICES) # Format of the album
    release_date = models.DateField(validators=[validate_release_date]) # Release date of the album
    slug = models.SlugField(unique=True,null=False, editable=False) # Slug for the album URL
    tracks = models.ManyToManyField(Songs, through='AlbumTracklist') #Tracks in the album


    def save(self, *args, **kwargs):
        # We will use dynamic slugs when routing, so they are updateable
        self.slug = slugify(self.title) # Create a URL-friendly slug from the title
        return super().save(*args, **kwargs)

    def __str__(self):
        return self.title

# Model for AlbumTrackList (intermediate model for Albums and Songs)
class AlbumTrackList(models.Model):
    song = models.ForeignKey(Songs, on_delete=models.CASCADE) # create this using the through model
    album = models.ForeignKey(Albums, on_delete=models.CASCADE)
    position = models.PositiveIntegerField(blank=True, null=True) # position of the song in the album

    class Meta:
        unique_together = ('album', 'song')
        ordering = ['position']

    def __str__(self):
        return f'{self.position}: {self.song.title} ({self.album.artist})' if self.position else f'{self.song.title} ({self.album.artist})'

#Model for MusicManagerUser (customer user model)
class MusicManagerUser(AbstractUser):
    display_name = models.CharField(max_length=512)

    ARTIST = 'artist'
    EDITOR = 'editor'
    VIEWER = 'viewer'

    PERMISSION_CHOICES = [
        (ARTIST, 'Artist'),
        (EDITOR, 'Editor'),
        (VIEWER, 'Viewer'),
    ]

    permission = models.CharField(max_length = 6,choices = PERMISSION_CHOICES)

    groups = models.ManyToManyField(Group, related_name='musicmanageruser_set')
    user_permissions = models.ManyToManyField(Permission, related_name='musicmanageruser_permissions')

    def __str__(self):
        return self.display_name

    def has_edit_permission(self):
        return self.permission == self.EDITOR

    def has_view_permission(self):
        return self.permission in {self.EDITOR, self.VIEWER}

    def can_view_album(self, album_artist):
        if self.permission == self.ARTIST:
            return self.display_name == album_artist
        return True
