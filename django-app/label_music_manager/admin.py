from django.contrib import admin
from .models import *

admin.site.register(Album)
admin.site.register(Songs)
admin.site.register(MusicManagerUser)
admin.site.register(AlbumTrackListItem)
