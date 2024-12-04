# Use this file to specify your subapp's routes

from django.urls import path
from .views import CustomLoginView, CustomLogoutView
from .views import (
    AlbumListView,
    AlbumDetailView,
    AlbumCreateView,
    AlbumUpdateView,
    AlbumDeleteView,
    HomePageView,
    AlbumListCreateAPIView,
    AlbumDetailAPIView,
    SongListCreateAPIView,
    SongDetailAPIView,
    AlbumTrackListView,
    AlbumTrackDetailAPIView,
    ListApiEndpoints,
    RegisterView
)

urlpatterns = [
    path('api/', ListApiEndpoints.as_view(), name='list-api-endpoints'),
    path('api/albums/', AlbumListCreateAPIView.as_view(), name = 'album-list-create-api'),
    path('api/albums/<int:pk>/', AlbumDetailAPIView.as_view(), name='album-detail-api'),
    path('', HomePageView.as_view(), name='home'),
    path('accounts/login/', CustomLoginView.as_view(), name='login'),
    path('accounts/logout/', CustomLogoutView.as_view(), name='logout'),
    path('accounts/register/', RegisterView.as_view(), name='register'),
    path('albums/', AlbumListView.as_view(), name='album_list'),
    path('albums/<int:pk>/', AlbumDetailView.as_view(), name='album_detail'),
    path('albums/new/', AlbumCreateView.as_view(), name='album_create'),
    path('albums/<int:pk>/edit/', AlbumUpdateView.as_view(), name='album_edit'),
    path('albums/<int:pk>/delete/', AlbumDeleteView.as_view(), name='album_delete'),
    path('albums/<int:id>/<slug:slug>/', AlbumDetailView.as_view(), name='album-detail'),
    path('api/songs/', SongListCreateAPIView.as_view(), name='song-list-create-api'),
    path('api/songs/<int:pk>/', SongDetailAPIView.as_view(), name='song-detail-api'),
    path('api/tracklist/', AlbumTrackListView.as_view(), name='tracklist-list-create-api'),
    path('api/tracklist/<int:pk>/', AlbumTrackDetailAPIView.as_view(), name='tracklist-detail-api'),
]

