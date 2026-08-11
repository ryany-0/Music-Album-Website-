
from django.test import TestCase, Client
from django.contrib.auth.models import Permission
from .models import *
from django.contrib.contenttypes.models import ContentType
from .forms import *



class ViewTests(TestCase):

	def setUp(self):
		Album.objects.create(cover_image="no_cover.jpg", title="TestAlbum", description="This is my test album", artist="Tester", price="1.99", release_date="2024-04-05" , format="DD") #id=1
		Album.objects.create(cover_image="no_cover.jpg", title="Worst Songs", description="Worst Songs of 2024", artist="worst hits", price="5.99", format="CD", release_date="2024-04-05") #id=2

		Songs.objects.create(title= "Testing", length="124") #id = 1
		Songs.objects.create(title= "Horrible", length="234") #id = 2

		User.objects.create_user(username="Artist", password="password") #id = 1
		User.objects.create(username="Editor", password="password") #id = 2
		User.objects.create(username="Viewer", password="password") #id = 3
	
	
		artist = User.objects.get(username="Artist")
		MusicManagerUser.objects.create(user= artist, display_name= 'artist')
		editor = User.objects.get(username="Editor")
		MusicManagerUser.objects.create(user= editor, display_name= 'editor')
		viewer = User.objects.get(username="Viewer")
		MusicManagerUser.objects.create(user= viewer, display_name= 'viewer')
		
		Album1 = Album.objects.get(id=1)
		Song1 = Songs.objects.get(id=1)
		tracklist = AlbumTrackListItem.objects.create(album=Album1, song=Song1, position=1)	
		
		#https://www.scaler.com/topics/django/permissions-in-django/ - to give each user different permissions
		content_type = ContentType.objects.get_for_model(MusicManagerUser)
		User_permission = Permission.objects.filter(content_type=content_type)
		artist.user_permissions.add(Permission.objects.get(codename='artist'))
		editor.user_permissions.add(Permission.objects.get(codename='editor'))
		viewer.user_permissions.add(Permission.objects.get(codename='viewer'))
# Testing Database items -------------------------------------	
	def testAlbum(self):
		Album1 = Album.objects.get(id=1)
		self.assertEqual(Album1.title, "TestAlbum")
		self.assertEqual(Album1.cover_image, "no_cover.jpg")
		self.assertEqual(Album1.description, "This is my test album")
		self.assertEqual(Album1.artist, "Tester")
		self.assertEqual(str(Album1.price), "1.99")
		self.assertEqual(str(Album1.release_date), "2024-04-05")
		self.assertEqual(Album1.format, "DD")
		self.assertEqual(Album1.slug, "testalbum") 

		
	def testSong(self):
		Song1 = Songs.objects.get(id=1)
		self.assertEqual(Song1.title, "Testing")
		self.assertEqual(Song1.length, 124)
		
	def testUser(self):
		user1 = User.objects.get(id=1)
		user_profile= MusicManagerUser.objects.get(user_id=1)
		self.assertEqual(user1.username, "Artist")
		self.assertEqual(user_profile.display_name, "artist")
		self.assertEqual(user1.has_perm("label_music_manager.artist"), True)
		
	def testTrackList(self):
		tracks = AlbumTrackListItem.objects.get(album_id=1)
		self.assertEqual(tracks.album.title, "TestAlbum")
		self.assertEqual(tracks.song.title, "Testing")
		self.assertEqual(tracks.position, 1)
#STATUS TESTING -----------------------------------------------
	def testLoginPage(self): #testing if page loads	
		c = Client()
		response = c.get("/accounts/login/")
		self.assertEqual(response.status_code, 200)
	
		
	def testHomePage(self):
		c = Client()
		response = c.get("/")
		self.assertEqual(response.status_code, 200)
		
	def testSpecificAlbum(self):
		c = Client()
		response = c.get("/albums/1/", id=1) # need to fix
		self.assertEqual(response.status_code, 200)
		
	#these are testing if the user can access the page not; whether they are submitting /changing any data	
	def testStatusAlbumCreatingForm(self):
		#user is not authorized
		c = Client()
		response = c.get("/albums/new/")
		self.assertEqual(response.status_code, 403)
		 #if user is logged in
		
		c = Client()
		c.force_login(User.objects.get(username="Editor"), backend=None)
		response = c.get("/albums/new/")
		self.assertEqual(response.status_code, 200)

		#logged in unauthorised users
		c = Client()
		c.force_login(User.objects.get(username="Artist"), backend=None)
		response = c.get("/albums/new/")
		self.assertEqual(response.status_code, 403)



	def testEditAlbum(self):
		#if not logged in
		c = Client()
		response = c.get("/albums/1/edit/") 
		self.assertEqual(response.status_code, 403)
		
		#if authorised
		c = Client()
		c.force_login(User.objects.get(username="Editor"), backend=None)
		response = c.get("/albums/1/edit/") 
		self.assertEqual(response.status_code, 200)
		
		#logged in unauthorised users
		c = Client()
		c.force_login(User.objects.get(username="Artist"), backend=None)
		response = c.get("/albums/1/edit/")
		self.assertEqual(response.status_code, 403)
		
	def testDeleteAlbum(self):
		# if not logged in
		c = Client()
		response = c.get("/albums/1/delete/") 
		self.assertEqual(response.status_code, 403)

		#if user is authorised
		c = Client()
		c.force_login(User.objects.get(username="Editor"), backend=None)
		response = c.get("/albums/1/delete/") 
		self.assertEqual(response.status_code, 200)
		
		#logged in unauthorised users
		c = Client()
		c.force_login(User.objects.get(username="Artist"), backend=None)
		response = c.get("/albums/1/delete/")
		self.assertEqual(response.status_code, 403)
		


	def testCreateAlbumAuthorisedUsers(self):  #test authorised users can create albums
		context={
			"cover_image":"no_cover.jpg", 
			"title":"TestingAlbum",
			"description":"This is a temporary album",
			"artist":"Tester",
			"price":"5.22",
			"release_date":"2024-04-05",
			"format":"DD"
			}
		form = AlbumForm(context)
		self.assertTrue(form.is_valid())
		c = Client()
		c.force_login(User.objects.get(username="Editor"), backend=None)
		response = c.post("/albums/new/", context)

		self.assertRedirects(response, "/") #once valid form it redirects users back to home page 
		self.assertEqual(Album.objects.count(), 3)
		self.assertEqual(Album.objects.get(title="TestingAlbum").title, "TestingAlbum")
		
	def testInvalidAlbum(self):
		context ={
			"cover_image":"no_cover.jpg", 
			"title":"invaludAlbum",
			"description":"Prices shouldnt be negative",
			"artist":"a",
			"price":"-10",
			"release_date":"2024-04-05",
			"format":"DD"
		}
		form = AlbumForm(context)
		self.assertFalse(form.is_valid()) #form shouldnt be valid
		c = Client()
		c.force_login(User.objects.get(username="Editor"), backend=None)
		response = c.post("/albums/new/", context)

		self.assertEqual(Album.objects.count(), 2)


	def testCreateAlbumUnauthorised(self): #unauthorised cant create albums
		Song1 = Songs.objects.get(id=1)
		context={
			"cover_image":"no_cover.jpg", 
			"title":"ThisShouldntExist",
			"description":"This Should Not Exist",
			"artist":"Tester",
			"price":"5.22",
			"release_date":"2024-04-05",
			"format":"DD"
			}
			
		form = AlbumForm(context)
		self.assertTrue(form.is_valid())
		c = Client()
		c.force_login(User.objects.get(username="Artist"), backend=None) # artist cant create albums
		response = c.post("/albums/new/", context)
		self.assertEqual(response.status_code, 403)
		self.assertEqual(Album.objects.count(), 2)
		
	
	def testEditAlbum(self):
		Album1 = Album.objects.get(id=1)
		form = AlbumForm(instance = Album1)
		context = {
			"cover_image":"no_cover.jpg",
			"title":"UpdatedAlbum",  #this field has changed
			"description":"This is my test album",
			"artist":"Tester",
			"price":"1.99",
			"release_date":"2024-04-05",
			"format":"DD"}
		c = Client()
		c.force_login(User.objects.get(username="Editor"), backend=None)
		response = c.post("/albums/1/edit/", context)
		self.assertEqual(Album.objects.count(), 2) # this shows new album is not being created
		self.assertEqual(Album.objects.get(id=1).title, "UpdatedAlbum")
		self.assertRedirects(response, "/albums/1/")	
		
	def testEditAlbumUnauthorised(self):
		Album1 = Album.objects.get(id=1)
		form = AlbumForm(instance = Album1)
		context = {
			"cover_image":"no_cover.jpg",
			"title":"UpdatedAlbum",  #this field has changed
			"description":"This is my test album",
			"artist":"Tester",
			"price":"1.99",
			"release_date":"2024-04-05",
			"format":"DD"}
		c = Client()
		c.force_login(User.objects.get(username="Viewer"), backend=None)
		response = c.post("/albums/1/edit/", context)
		self.assertEqual(Album.objects.count(), 2) # this shows new album is not being created
		self.assertEqual(Album.objects.get(id=1).title, "TestAlbum")
		self.assertEqual(response.status_code, 403)	
		
		
	def testDeleteAlbumAuthorisedUsers(self): #authorised users can delete albums
		#authorised user can delete album
		Album1 = Album.objects.get(id=1)
		c = Client()
		c.force_login(User.objects.get(username="Editor"), backend=None)
		response = c.post("/albums/1/delete/")
		self.assertEqual(Album.objects.count(), 1)
		
		
	def testDeleteAlbumUnauthorisedUsers(self):
		#showing unauthorised users cant delete albums
		c = Client()
		c.force_login(User.objects.get(username="Viewer"), backend=None)
		response = c.post("/albums/1/delete/")
		self.assertEqual(Album.objects.count(), 2)
		self.assertEqual(response.status_code, 403)
		
		
		
	def testSuccessfulLogin(self):
		c = Client()
		response = c.post("/accounts/login/", {"username":"Artist", "password":'password'})
		self.assertRedirects(response, "/")
		self.assertEqual(response.status_code, 302)
		
	
	def testUnSuccessfulLogin(self):
		c = Client()
		response = c.post("/accounts/login/", {"username":"Artist", "password":"password_wrong"})
		self.assertEqual(response.status_code, 200) # if user enters incorrect details they remain on login page
		
	def testAPI(self):
		c = Client()
		response = c.get("/api/")
		self.assertEqual(response.status_code, 200)

	def testAPI_Albums(self):
		c = Client()
		response = c.get("/api/albums/")
		self.assertEqual(Album.objects.count(), 2)
		self.assertEqual(Album.objects.get(id=1).title, "TestAlbum")

		
	def testAPI_Tracklist(self):
		c = Client()
		response = c.get("/api/tracklist/")
		self.assertEqual(AlbumTrackListItem.objects.count(), 1)
		self.assertEqual(AlbumTrackListItem.objects.get(id=1).album.title,"TestAlbum")
		self.assertEqual(AlbumTrackListItem.objects.get(id=1).song.title,"Testing")
		self.assertEqual(AlbumTrackListItem.objects.get(id=1).position,1)
		
	def testAPI_Songs(self):
		c = Client()
		response = c.get("/api/songs/")
		self.assertEqual(Songs.objects.count(), 2)
		self.assertEqual(Songs.objects.get(id=1).title, "Testing")
