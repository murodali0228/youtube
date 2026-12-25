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
class CreatePhotoView(View):
    def get(self, request):
        form = PhotoForm()
        return render(
            request, 'photos/create_photo.html',
            {'form': form})

    def post(self, request):
        form = PhotoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('photos')
        return render(
            request, 'photos/create_photo.html',
            {'form': form})

class DetailPhotoView(View):
    def get(self, request, pk):
        photos = get_object_or_404(Photo, pk=pk)
        return render(
            request, 'photos/detail_photo.html',
            {'photos': photos,}

        )
class DeletePhotoView(View):
    def get(self, request, pk):
        photo = get_object_or_404(Photo, pk=pk)
        return render(
            request,
            'photos/delete_photo.html',
            {'photo': photo}
        )

    def post(self, request, pk):
        photo = get_object_or_404(Photo, pk=pk)
        photo.delete()
        return redirect('photos')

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
class CreateVideoView(View):
    def get(self, request):
        form = VideoForm()
        return render(
            request, 'videos/create_video.html',
            {'form': form})

    def post(self, request):
        form = VideoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('videos')
        return render(
            request, 'videos/create_video.html',
            {'form': form})

class DetailVideoView(View):
    def get(self, request, pk):
        videos = get_object_or_404(Video, pk=pk)
        return render(
            request, 'videos/detail_video.html',
            {'videos': videos,}

        )
class DeleteVideoView(View):
    def get(self, request, pk):
        video = get_object_or_404(Video, pk=pk)
        return render(
            request,
            'videos/delete_video.html',
            {'video': video}
        )

    def post(self, request, pk):
        video = get_object_or_404(Video, pk=pk)
        video.delete()
        return redirect('videos')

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

class CreateAudioView(View):
    def get(self, request):
        form = AudioForm()
        return render(
            request, 'audios/create_audio.html',
            {'form': form})

    def post(self, request):
        form = AudioForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('audios')
        return render(
            request, 'audios/create_audio.html',
            {'form': form})

class DetailAudioView(View):
    def get(self, request, pk):
        audio = get_object_or_404(Audio, pk=pk)
        return render(
            request,
            'audios/detail_audio.html',
            {'audio': audio}
        )


class DeleteAudioView(View):
    def get(self, request, pk):
        audio = get_object_or_404(Audio, pk=pk)
        return render(
            request,
            'audios/delete_audio.html',
            {
                'audio': audio,
            }
        )
    def post(self, request, pk):
        audio = get_object_or_404(Audio, pk=pk)
        audio.delete()
        return redirect('audios')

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

class CreateFileView(View):
    def get(self, request):
        form = FileForm()
        return render(
            request, 'files/create_file.html',
            {'form': form})

    def post(self, request):
        form = FileForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('files')
        return render(
            request, 'files/create_file.html',
            {'form': form})

class DetailFileView(View):
    def get(self, request, pk):
        files = get_object_or_404(File, pk=pk)
        return render(
            request, 'files/detail_file.html',
            {'files': files,}

        )
class DeleteFileView(View):
    def get(self, request, pk):
        file = get_object_or_404(File, pk=pk)
        return render(
            request,
            'files/delete_file.html',
            {'file': file}
        )

    def post(self, request, pk):
        file = get_object_or_404(File, pk=pk)
        file.delete()
        return redirect('files')