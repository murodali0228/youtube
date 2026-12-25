from django.urls import path
from .views import (
    HomeView,
    PhotoView,DetailPhotoView,CreatePhotoView,DeletePhotoView,
    VideoView,DetailVideoView,CreateVideoView,DeleteVideoView,
    AudioView,DetailAudioView,CreateAudioView,DeleteAudioView,
    FileView,DetailFileView,CreateFileView,DeleteFileView,

)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),

    path('photos/', PhotoView.as_view(), name='photos'),
    path('photos/<int:pk>/', DetailPhotoView.as_view(), name='detail_photo'),
    path('photos/create/', CreatePhotoView.as_view(), name='create_photo'),
    path('photos/<int:pk>/delete/', DeletePhotoView.as_view(), name='delete_photo'),

    path('videos/', VideoView.as_view(), name='videos'),
    path('videos/<int:pk>/', DetailVideoView.as_view(), name='detail_video'),
    path('videos/create/', CreateVideoView.as_view(), name='create_video'),
    path('videos/<int:pk>/delete/', DeleteVideoView.as_view(), name='delete_video'),

    path('audios/', AudioView.as_view(), name='audios'),
    path('audios/<int:pk>/', DetailAudioView.as_view(), name='detail_audio'),
    path('audios/create/', CreateAudioView.as_view(), name='create_audio'),
    path('audios/<int:pk>/delete/', DeleteAudioView.as_view(), name='delete_audio'),

    path('files/', FileView.as_view(), name='files'),
    path('files/<int:pk>/', DetailFileView.as_view(), name='detail_file'),
    path('files/create/', CreateFileView.as_view(), name='create_file'),
    path('files/<int:pk>/delete/', DeleteFileView.as_view(), name='delete_file'),

]