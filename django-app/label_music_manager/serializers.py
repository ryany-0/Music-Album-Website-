
from rest_framework import serializers
from . import models 
import datetime


class SongSerializers(serializers.HyperlinkedModelSerializer):
	#url = serializers.SerializerMethodField()
	class Meta:
		model = models.Songs
		fields = ['id', 'url', 'title', 'length']

		
#https://stackoverflow.com/questions/64268058/django-serializer-getting-attribute-from-another-model
class AlbumSerializers(serializers.HyperlinkedModelSerializer):
	tracks = SongSerializers(many=True, read_only=True)  #source is case sensitive 
	description_short = serializers.SerializerMethodField()
	release_year = serializers.SerializerMethodField()
	total_playtime = serializers.SerializerMethodField()

	class Meta:
		model = models.Album
		fields = ['id','total_playtime', 'description_short' ,'release_year', 'tracks', 'url', 'cover_image', 'title', 'description', 'artist', 'price', 'format', 'release_date', 'slug']

	#https://www.geeksforgeeks.org/how-to-change-field-name-in-django-rest-framework-serializer/
	#obj refers to the specific instance - https://stackoverflow.com/questions/71363269/what-is-obj-while-creating-custom-list-display-in-the-django-modeladmin
	def get_description_short(self, obj):
		short_description = obj.description
		if len(short_description) > 255:
			short_description =  short_description[:255] + "..."
		return short_description

	def get_release_year(self, obj):
		return obj.release_date.year

	#https://stackoverflow.com/questions/65203338/iterate-over-django-m2m-through-model-objects 
	def get_total_playtime(self, obj):
		obj.playtime = 0
		for i in obj.albumtracklistitem_set.all():
			obj.playtime += i.song.length

				
		return obj.playtime	
	

	
		



class TracklistSerializers(serializers.HyperlinkedModelSerializer):
	song = serializers.SerializerMethodField()
	album = serializers.SerializerMethodField()
	class Meta:
		model = models.AlbumTrackListItem
		fields = ['id', 'position', 'song', 'album']
		
		
		
	def get_song(self, obj):
		return obj.song_id
		
	def get_album(self, obj):
		return obj.album_id
