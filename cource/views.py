from django.db.models import Q
from django.shortcuts import render,  redirect, get_object_or_404
from django.views import View
from .models import Photo,Video,Audio, File
from .forms import VideoForm, PhotoForm, FileForm, AudioForm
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

class DetailPhotoView(View):
    def get(self, request, pk):
        photos = get_object_or_404(Photo, pk=pk)
        return render(
            request, 'photos/detail_photo.html',
            {'photos': photos,}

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

class DetailVideoView(View):
    def get(self, request, pk):
        videos = get_object_or_404(Video, pk=pk)
        return render(
            request, 'videos/detail_video.html',
            {'videos': videos,}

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
class DetailAudioView(View):
    def get(self, request, pk):
        audios = get_object_or_404(Audio, pk=pk)
        return render(
            request, 'audios/detail_audio.html',
            {'audios': audios,}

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

class DetailFileView(View):
    def get(self, request, pk):
        files = get_object_or_404(File, pk=pk)
        return render(
            request, 'files/detail_file.html',
            {'files': files,}

        )
