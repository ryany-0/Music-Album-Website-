from .models import *
from .serializers import *
from .forms import *
from rest_framework import viewsets, status
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.http import HttpResponseForbidden
from django.views import View
from django.contrib import messages





class home(viewsets.ModelViewSet):
	serializer_class = AlbumSerializers
	def list(self, request):
		context = {}
		if request.user.is_authenticated:
			try:
				user_profile = MusicManagerUser.objects.get(user_id=request.user.id).display_name
			except:
				user_profile = ""
			context['display_name']= user_profile

		if request.user.has_perm("label_music_manager.artist"): 
			context["albums"] = Album.objects.filter(artist=user_profile)
		else: 

			context['albums'] = Album.objects.all()
 
		return render(request, 'label_music_manager/index.html', context)


		
def createNewAlbum(request):
	if request.user.has_perm("label_music_manager.editor"):
		context = {}
		try:
			user_profile= MusicManagerUser.objects.get(user_id=request.user.id).display_name
		except:
			user_profile = ""
		context['display_name']= user_profile
		if request.method=='POST':
			form = AlbumForm(request.POST, request.FILES or None)
			if form.is_valid():
				form.save()
				messages.success(request, 'Album Created Successfully')
				return redirect("/")
				
		else:
			form = AlbumForm()
		context['form']=form
		return render(request, "label_music_manager/newalbum.html", context) 
	else:
		return HttpResponseForbidden()
		
		

#https://docs.djangoproject.com/en/5.1/ref/class-based-views/base/#django.views.generic.base.View - since viewset wasnt working
class albumID(View):
	def get(self, request, *args, **kwargs):
		Album_id = self.kwargs['id']
		context={}
		context['albums'] =  Album.objects.filter(id=Album_id)
		context['songs'] = AlbumTrackListItem.objects.filter(album_id=Album_id)
		if request.user.is_authenticated:
			try:
				user_profile= MusicManagerUser.objects.get(user_id=request.user.id).display_name
			except:
				user_profile = ""
			context['display_name']= user_profile
		return render(request, 'label_music_manager/albumview.html', context)
		
		
def editAlbum(request, **kwargs):
		
	context = {}
	if request.user.is_authenticated:
		try:
			user_profile= MusicManagerUser.objects.get(user_id=request.user.id).display_name
		except:
			user_profile = ""
		context['display_name']= user_profile
		album_id = kwargs['id']
		album = Album.objects.get(id = album_id)
		
		if request.user.has_perm("label_music_manager.editor") or user_profile == album.artist:
			if request.method=='POST':
				form = AlbumForm(request.POST, request.FILES, instance=album)
				if form.is_valid():
					form.save()
					messages.success(request, 'Album Updated Successfully')
					return redirect(f'/albums/{album_id}/' )
				
			else:
				form = AlbumForm(instance=album)
			context['form']=form
			
			return render(request, "label_music_manager/editAlbum.html", context)
		else:
			return HttpResponseForbidden()
	else: 
		return HttpResponseForbidden()
		
				
def deleteAlbum(request, **kwargs):
	
	if not request.user.has_perm("label_music_manager.editor"):
		return HttpResponseForbidden()	
	context = {}
	try:
		user_profile= MusicManagerUser.objects.get(user_id=request.user.id).display_name
	except:
		user_profile = ""
	context['display_name']= user_profile
	album_id = kwargs['id']
	album = Album.objects.get(id=album_id) 
	if request.method =='POST':
		album.delete()
		messages.success(request, 'Album Deleted Successfully')
		return redirect("/")
	
	return render(request, "label_music_manager/delete_album.html", context)
	
	
	
	
		
