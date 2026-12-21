from django.db.models import Q
from django.shortcuts import render, redirect,get_object_or_404
from django.views import View
from .models import Photo,Video,Audio, File
from .forms import PhotoForm, VideoForm, AudioForm, FileForm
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

    def get(self, request):
        form = PhotoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('photos')
        photos = Photo.objects.all()
        return render(request, 'photo.html', {'photos': photos, 'form': form})
class DetailPhotoView(View):
    def get(self, request, pk):
        photo = get_object_or_404(Photo, pk=pk)
        return render(request, 'detail_photo.html', {'photo': photo})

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

    def get(self, request):
        form = VideoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('videos')
        videos = Video.objects.all()
        return render(request, 'video.html', {'videos': videos, 'form': form})

class DetailVideoView(View):
    def get(self, request, pk):
        video = get_object_or_404(Video, pk=pk)
        return render(request, 'detail_video.html', {'video': video})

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

    def post(self, request):
        form = AudioForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('audios')
        audios = Audio.objects.all()
        return render(request, 'audio.html', {'audios': audios, 'form': form})

class DetailAudioView(View):
    def get(self, request, pk):
        audio = get_object_or_404(Audio, pk=pk)
        return render(request, 'detail_audio.html', {'audio': audio})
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

    def get(self, request):
        form = FileForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('files')
        files = File.objects.all()
        return render(request, 'file.html', {'files': files, 'form': form})

class DetailFileView(View):
    def get(self, request, pk):
        file = get_object_or_404(File, pk=pk)
        return render(request, 'detail_file.html', {'file': file})
