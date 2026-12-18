from django.db.models import Q
from django.shortcuts import render
from django.views import View
from .models import Photo, Video, Audio, File
class HomeView(View):
    def get(self, request):
        return render(
            request,
            'home.html',
        )
class PhotoView(View):
    def get(self, request):
        search = request.GET.get('search', '')
        if search:
            photos = Photo.objects.filter(
                Q(title__icontains=search)
            )
        else:
            photos = Photo.objects.all()
        return render(
            request,
            'photos/list_photo.html',
            {
                'photos': photos,
                'search': search,
            }
        )
class VideoView(View):
    def get(self, request):
        search = request.GET.get('search', '')
        if search:
            videos = Video.objects.filter(
                Q(title__icontains=search)
            )
        else:
            videos = Video.objects.all()
        return render(
            request,
            'videos/list_video.html',
            {
                'videos': videos,
                'search': search,
            }
        )
class AudioView(View):
    def get(self, request):
        search = request.GET.get('search', '')
        if search:
            audios = Audio.objects.filter(
                Q(title__icontains=search)
            )
        else:
            audios = Audio.objects.all()
        return render(
            request,
            'audios/list_audio.html',
            {
                'audios': audios,
                'search': search,
            }
        )
class FileView(View):
    def get(self, request):
        search = request.GET.get('search', '')
        if search:
            files = File.objects.filter(
                Q(title__icontains=search)
            )
        else:
            files = File.objects.all()
        return render(
            request,
            'files/list_file.html',
            {
                'files': files,
                'search': search,
            }
        )