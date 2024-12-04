# Write your serialisers here
from rest_framework import serializers
from .models import Songs, Albums, AlbumTrackList

class AlbumSerializer(serializers.ModelSerializer):
    class Meta:
        model = Albums
        fields = [ # List all fields except 'slug'
            'id', 'cover_image', 'title', 'description', 'artist', 'price', 'format', 'release_date', 'tracks']

class SongSerializer(serializers.ModelSerializer):
    class Meta:
        model = Songs
        fields = '__all__'  # Include the fields you want to expose in the API


class AlbumTrackListSerializer(serializers.ModelSerializer):
    class Meta:
        model = AlbumTrackList
        fields = ['song', 'album', 'position']

