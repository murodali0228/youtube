from django import forms
from .models import Video, Photo, File, Audio

class VideoForm(forms.ModelForm):
    class Meta:
        model = Video
        fields = ['title', 'video']

class PhotoForm(forms.ModelForm):
    class Meta:
        model = Photo
        fields = ['title', 'photo']

class FileForm(forms.ModelForm):
    class Meta:
        model = File
        fields = ['title', 'file']

class AudioForm(forms.ModelForm):
    class Meta:
        model = Audio
        fields = ['title', 'audio']
