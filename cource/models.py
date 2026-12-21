from django.db import models

class TimeStampedModel(models.Model):
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    class Meta:
        abstract = True
class Photo(TimeStampedModel):
    title = models.CharField(max_length=200)
    photo = models.ImageField(upload_to='photos')

class Video(TimeStampedModel):
    title = models.CharField(max_length=200)
    video = models.FileField(upload_to='videos')

class Audio(TimeStampedModel):
    title = models.CharField(max_length=200)
    audio = models.FileField(upload_to='audios')

class File(TimeStampedModel):
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to='files')