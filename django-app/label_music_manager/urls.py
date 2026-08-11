from django.urls import path, include
from . import views
from . import api_views
from rest_framework import routers
#for API
router = routers.DefaultRouter()
router.register(r'albums', api_views.Album)
router.register(r'songs', api_views.Songs)
router.register(r'tracklist', api_views.Tracklist)

urlpatterns = [
	#BOP
	path('', views.home.as_view({'get':'list'}), name='home'),
	path('albums/', views.createNewAlbum, name='albums'),  
	path('albums/<int:id>/', views.albumID.as_view(), name="id_album"),
	path('albums/new/', views.createNewAlbum, name='new_album'),
	path('albums/<int:id>/edit/', views.editAlbum, name='edit_album'),
	path('albums/<int:id>/delete/', views.deleteAlbum, name='delete_album'),
	path('albums/<int:id>/<slug:slug>/', views.albumID.as_view()),
	
	#API
	path('api/', include(router.urls)),
	path('api/albums/', api_views.Album.as_view({'get': 'list'})),
	path('api/albums/<int:id>/', api_views.AlbumID.as_view({'get': 'list'})),
	path('api/songs/', api_views.Songs.as_view({'get': 'list'})),
	path('api/songs/<int:id>/', api_views.SongsID.as_view({'get': 'list'})),
	path('api/tracklist/', api_views.Tracklist.as_view({'get': 'list'})),
	path('api/tracklist/<int:id>/', api_views.TracklistID.as_view({'get': 'list'})),
]
