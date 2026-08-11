from django import forms
from .models import *


class AlbumForm(forms.ModelForm):
	class Meta:
		model=Album
		
		fields = ['cover_image', 'title', 'description', 'artist' ,'price', 'release_date', 'format', 'tracks']
