from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from .models import Albums, Songs, AlbumTrackList

class MusicManagerTestCase(TestCase):
    def setUp(self):
        # Setup initial data for the tests
        self.user = get_user_model().objects.create_user(username='testuser', password='password')
        self.album = Albums.objects.create(
            cover_image='image.png',
            title='Test Album',
            description='A test album',
            artist='Test Artist',
            price=9.99,
            format='CD',
            release_date='2024-01-01'
        )
        self.song = Songs.objects.create(
            title='Test Song',
            length=300
        )
        AlbumTrackList.objects.create(album=self.album, song=self.song, position=1)

    def test_album_creation(self):
        self.assertEqual(self.album.title, 'Test Album')
        self.assertEqual(self.album.artist, 'Test Artist')

    def test_song_creation(self):
        self.assertEqual(self.song.title, 'Test Song')

    def test_album_track_list(self):
        track_list = AlbumTrackList.objects.filter(album=self.album)
        self.assertEqual(track_list.count(), 1)
        self.assertEqual(track_list.first().song.title, 'Test Song')

    def test_home_page_view(self):
        self.client.login(username='testuser', password='password')
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'home.html')
        self.assertContains(response, 'Test Album')

    def test_album_detail_view(self):
        self.client.login(username='testuser', password='password')
        response = self.client.get(reverse('album_detail', args=[self.album.id]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'album_detail.html')
        self.assertContains(response, 'Test Album')

    def test_album_create_view_forbidden(self):
        self.client.login(username='testuser', password='password')
        response = self.client.get(reverse('album_create'))
        self.assertEqual(response.status_code, 403)
