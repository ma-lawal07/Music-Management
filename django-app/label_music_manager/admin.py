from django.contrib import admin

from label_music_manager.models import Songs, Albums, AlbumTrackList, MusicManagerUser

admin.site.register(Songs)
admin.site.register(Albums)
admin.site.register(AlbumTrackList)
admin.site.register(MusicManagerUser)

