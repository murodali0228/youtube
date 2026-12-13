from django.contrib import admin
from .models import Photo, Video, Audio, File

@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = ('title', 'photo')
@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ('title', 'video')
@admin.register(Audio)
class AudioAdmin(admin.ModelAdmin):
    list_display = ('title', 'audio')
@admin.register(File)
class FileAdmin(admin.ModelAdmin):
    list_display = ('title', 'file')