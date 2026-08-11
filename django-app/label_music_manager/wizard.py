import data_wizard
from .models import *

data_wizard.register(Album)
data_wizard.register(Songs)
data_wizard.register(MusicManagerUser)
data_wizard.register(AlbumTrackListItem)
