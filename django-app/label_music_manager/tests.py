from django.test import TestCase, Client
from django.urls import reverse
from .models import Songs, Albums, AlbumTrackList, MusicManagerUser
from .serializers import AlbumSerializer, SongSerializer, AlbumTrackListSerializer

class MusicManagerTestCase(TestCase):

    def setUp(self):
        self.client = Client()
        self.artist = MusicManagerUser.objects.create_user(
            username='artist_user',
            password='password',
            display_name='Test Artist',
            permission=MusicManagerUser.ARTIST
        )
        self.album = Albums.objects.create(
            title='Test Album',
            artist='Test Artist',
            description='Test Album Description',
            price=9.99,
            format='CD',
            release_date='2024-12-01'
        )
        self.song = Songs.objects.create(
            title='Test Song',
            length=180
        )
        self.album.tracks.add(self.song)
        self.track = AlbumTrackList.objects.create(
            album=self.album,
            song=self.song,
            position=1
        )

    def test_album_serializer(self):
        serializer = AlbumSerializer(instance=self.album)
        data = serializer.data
        self.assertEqual(data['title'], 'Test Album')
        self.assertEqual(data['artist'], 'Test Artist')
        self.assertEqual(data['description'], 'Test Album Description')
        self.assertEqual(data['price'], '9.99')

    def test_song_serializer(self):
        serializer = SongSerializer(instance=self.song)
        data = serializer.data
        self.assertEqual(data['title'], 'Test Song')
        self.assertEqual(data['length'], 180)

    def test_album_track_list_serializer(self):
        serializer = AlbumTrackListSerializer(instance=self.track)
        data = serializer.data
        self.assertEqual(data['album'], self.album.id)
        self.assertEqual(data['song'], self.song.id)
        self.assertEqual(data['position'], 1)

    def test_album_list_view(self):
        self.client.login(username='artist_user', password='password')
        response = self.client.get(reverse('albums_list'))
        self.assertEqual(response.status_code, 200)
        self.assertIn('Test Album', response.content.decode())

    def test_album_detail_view(self):
        self.client.login(username='artist_user', password='password')
        response = self.client.get(reverse('album_detail', args=[self.album.slug]))
        self.assertEqual(response.status_code, 200)
        self.assertIn('Test Album Description', response.content.decode())
