from .models import *
from .serializers import *
from rest_framework.response import Response
from rest_framework import viewsets, status



class Album(viewsets.ModelViewSet):
	queryset = Album.objects.all()
	serializer_class = AlbumSerializers
	
	def list(self, request):
		queryset = self.get_queryset()
		serializer = self.serializer_class(queryset, many=True, context={'request':request})
		return Response(serializer.data)

class AlbumID(viewsets.ModelViewSet):
	serializer_class = AlbumSerializers
	
	def get_queryset(self):
		album_id = self.kwargs['id']
		return models.Album.objects.filter(id=album_id)
		
	
class Songs(viewsets.ModelViewSet):
	queryset = Songs.objects.all()
	serializer_class = SongSerializers
	
	def list(self, request):
		queryset = self.get_queryset()
		serializer = self.serializer_class(queryset, many=True, context={'request':request})
		return Response(serializer.data)
		
		
class SongsID(viewsets.ModelViewSet):
	serializer_class = SongSerializers
	
	def get_queryset(self):
		songs_id = self.kwargs['id']
		return models.Songs.objects.filter(id=songs_id)
		
class Tracklist(viewsets.ModelViewSet):
	queryset = AlbumTrackListItem.objects.all()
	serializer_class = TracklistSerializers
	
	def list(self, request):
		queryset = self.queryset
		serializer = self.serializer_class(queryset, many=True, context={'request':request})
		return Response(serializer.data)
		
		
class TracklistID(viewsets.ModelViewSet):
	serializer_class = TracklistSerializers
	
	def get_queryset(self):
		tracklist_id = self.kwargs['id']
		return models.Songs.AlbumTrackListItem.filter(id=tracklist_id)
