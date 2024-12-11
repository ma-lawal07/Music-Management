from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from ...models import Albums, Songs, AlbumTrackList

class Command(BaseCommand):
    help = 'Seed the database with initial data'

    def handle(self, *args, **kwargs):
        # Create a test user if it doesn't already exist
        if not User.objects.filter(username='testuser').exists():
            user = User.objects.create_user(username='testuser', password='password')
        else:
            user = User.objects.get(username='testuser')

        # Create a test album
        album, created = Albums.objects.get_or_create(
            cover_image='image.png',
            title='Test Album',
            description='A test album',
            artist='Test Artist',
            price=9.99,
            format='CD',
            release_date='2024-01-01'
        )

        # Create a test song
        song, created = Songs.objects.get_or_create(
            title='Test Song',
            length=300
        )

        # Create an album track list entry
        AlbumTrackList.objects.get_or_create(album=album, song=song, position=1)

        self.stdout.write(self.style.SUCCESS('Successfully seeded the database'))
