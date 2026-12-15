from django.db.models import Q
from django.shortcuts import render
from django.views import View
from .models import Photo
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
            }
        )