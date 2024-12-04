# Use this file for your API viewsets only
# E.g., from rest_framework import ...
from .serializers import AlbumSerializer, SongSerializer, AlbumTrackListSerializer
from rest_framework import generics
from .models import Albums, Songs, MusicManagerUser, AlbumTrackList
from rest_framework.permissions import AllowAny
from django.urls import reverse_lazy, reverse
from rest_framework.response import Response
from rest_framework.views import APIView

class AlbumDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Albums.objects.all()
    serializer_class = AlbumSerializer
    permission_classes = [AllowAny]

class SongListCreateAPIView(generics.ListCreateAPIView):
    queryset = Songs.objects.all()
    serializer_class = SongSerializer

class SongDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Songs.objects.all()
    serializer_class = SongSerializer

class AlbumTrackListView(generics.ListCreateAPIView):
    queryset = AlbumTrackList.objects.all()
    serializer_class = AlbumTrackListSerializer

class AlbumTrackDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = AlbumTrackList.objects.all()
    serializer_class = AlbumTrackListSerializer

class AlbumListCreateAPIView(generics.ListCreateAPIView):
    queryset = Albums.objects.all()
    serializer_class = AlbumSerializer
    permission_classes = [AllowAny]

    def perform_create(self, serializer):
        serializer.save()

class ListApiEndpoints(APIView):
    permission_classes = [AllowAny]

    def get(self, request, *args, **kwargs):
        data = {
            'albums': {
                'list_create': reverse_lazy('album-list-create-api'),
                'detail': reverse_lazy('album-detail-api', kwargs={'pk': 1}).replace('/1/', '/<int:pk>/')
            },
            'songs': {
                'list_create': reverse_lazy('song-list-create-api'),
                'detail': reverse_lazy('song-detail-api', kwargs={'pk': 1}).replace('/1/', '/<int:pk>/')
            },
            'tracklist': {
                'list_create': reverse_lazy('tracklist-list-create-api'),
                'detail': reverse_lazy('tracklist-detail-api', kwargs={'pk': 1}).replace('/1/', '/<int:pk>/')
            }
        }
        return Response(data)