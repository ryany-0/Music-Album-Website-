
from django.db import models
from django.core.validators import MinValueValidator
from django.core.exceptions import ValidationError
from django.template.defaultfilters import slugify
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _
import datetime

#found positiveIntegerField from https://docs.djangoproject.com/en/5.1/topics/db/models/
class Songs(models.Model):
	title = models.CharField(null=False, blank=False, max_length=512)
	def validate_runtime(length):
		if length < 10:
			raise ValidationError(_("Length of Song is too short")) 
			
			
	length = models.PositiveIntegerField(null=False, blank=False, validators=[validate_runtime])
	
	
	def __str__(self):
        	return str(self.title)

class Album(models.Model):
	cover_image = models.ImageField(default='no_cover.jpg')
	title = models.CharField(null=False, blank=False, max_length=512) 
	description = models.TextField(null=True, blank=True)
	artist = models.CharField(null=False, blank=False, max_length=512)
	price = models.DecimalField(null=False, blank=False, decimal_places=2, max_digits=5, validators=[MinValueValidator(0.00)])
	
	class Format(models.TextChoices):
		DD = 'DD', _('Digital Download')
		CD = 'CD', _('CD')
		Vinyl = 'VL', _('Vinyl')
	format = models.CharField(choices=Format, null=False, blank=False, max_length=2)
	
	class Meta: 
		unique_together = ('title', 'artist', 'format') #to fulfil songs being unique in an album 
	
	#https://docs.python.org/3/library/datetime.html
	def validate_date(date):
		if date.today().year + 3 < date.year:
			raise ValidationError('The release date is too far in future')
	release_date = models.DateField(null=False, blank=False, validators=[validate_date])	
	
	
	slug = models.SlugField(null=True, blank=True)
	
	def save(self, *args, **kwargs):
		self.slug = slugify(self.title)	
		return super().save(*args, **kwargs)
		
	tracks = models.ManyToManyField(Songs, through='AlbumTrackListItem', blank=True)
	
	def __str__(self):
        	return str(self.title)




class AlbumTrackListItem(models.Model):
	album = models.ForeignKey(Album, on_delete=models.CASCADE)
	song = models.ForeignKey(Songs, on_delete=models.CASCADE)
	position = models.PositiveIntegerField(null=True, blank=True) 
	
	class Meta:
		unique_together = ('album', 'song') #cant have duplicate songs in the same album
	
	def __str__(self):
        	return str(self.album)
	
class MusicManagerUser(models.Model):
	user = models.ForeignKey(User, on_delete=models.CASCADE)
	display_name = models.CharField(null=False, blank=False, max_length=512) 

	class Meta:
		permissions = [
		("artist" , "Only see their own album"),
		("editor", "Full Edit Permissions"),
		("viewer", "View Only"),
		]
	
	def __str__(self):
        	return str(self.display_name)
