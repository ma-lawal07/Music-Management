from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User, Group
from .models import Albums, Songs, MusicManagerUser

class BaseTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        self.artist_group, _ = Group.objects.get_or_create(name='artist')
        self.editor_group, _ = Group.objects.get_or_create(name='editor')

        # Create a user and set a password
        self.artist_user = MusicManagerUser.objects.create_user(
            username='artist', password='password', display_name='Artist Name', permission='artist')
        self.editor_user = MusicManagerUser.objects.create_user(
            username='editor', password='password', display_name='Editor Name', permission='editor')

        # Add users to respective groups
        self.artist_user.groups.add(self.artist_group)
        self.editor_user.groups.add(self.editor_group)

        # Create test data
        self.song = Songs.objects.create(title='Test Song', length=180)
        self.album = Albums.objects.create(
            title='Test Album', artist='Artist Name', price=9.99, format='CD', release_date='2022-01-01')
        self.album.tracks.add(self.song)

class ViewsTestCase(BaseTestCase):

    def test_home_page_view(self):
        self.client.login(username='artist', password='password')
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'home.html')

    def test_album_list_view(self):
        self.client.login(username='editor', password='password')
        response = self.client.get(reverse('album_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'album_list.html')

    def test_album_detail_view(self):
        self.client.login(username='artist', password='password')
        response = self.client.get(reverse('album_detail', kwargs={'pk': self.album.pk}))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'album_detail.html')

    def test_album_create_view_editor(self):
        self.client.login(username='editor', password='password')
        response = self.client.get(reverse('album_create'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'album_form.html')

    def test_album_create_view_artist(self):
        self.client.login(username='artist', password='password')
        response = self.client.get(reverse('album_create'))
        self.assertEqual(response.status_code, 403)

    def test_album_update_view(self):
        self.client.login(username='artist', password='password')
        response = self.client.get(reverse('album_edit', kwargs={'pk': self.album.pk}))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'album_update.html')

    def test_album_delete_view(self):
        self.client.login(username='editor', password='password')
        response = self.client.get(reverse('album_delete', kwargs={'pk': self.album.pk}))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'album_confirm_delete.html')


class APITestCase(BaseTestCase):

    def test_album_list_create_api(self):
        self.client.login(username='editor', password='password')
        response = self.client.get(reverse('album-list-create-api'))
        self.assertEqual(response.status_code, 200)

    def test_album_detail_api(self):
        self.client.login(username='editor', password='password')
        response = self.client.get(reverse('album-detail-api', kwargs={'pk': self.album.pk}))
        self.assertEqual(response.status_code, 200)

    def test_song_list_create_api(self):
        self.client.login(username='editor', password='password')
        response = self.client.get(reverse('song-list-create-api'))
        self.assertEqual(response.status_code, 200)

    def test_song_detail_api(self):
        self.client.login(username='editor', password='password')
        response = self.client.get(reverse('song-detail-api', kwargs={'pk': self.song.pk}))
        self.assertEqual(response.status_code, 200)

    def test_album_track_list_api(self):
        self.client.login(username='editor', password='password')
        response = self.client.get(reverse('tracklist-list-create-api'))
        self.assertEqual(response.status_code, 200)

    def test_album_track_detail_api(self):
        self.client.login(username='editor', password='password')
        response = self.client.get(reverse('tracklist-detail-api', kwargs={'pk': self.album.pk}))
        self.assertEqual(response.status_code, 200)
