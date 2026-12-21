from django.urls import path
from .views import (
    HomeView,
    PhotoView,DetailPhotoView,
    VideoView,DetailVideoView,
    AudioView,DetailAudioView,
    FileView,DetailFileView,

)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),

    path('photos/', PhotoView.as_view(), name='photos'),
    path('photos/<int:pk>/', DetailPhotoView.as_view(), name='detail_photo'),

    path('videos/', VideoView.as_view(), name='videos'),
    path('videos/<int:pk>/', DetailVideoView.as_view(), name='detail_video'),

    path('audios/', AudioView.as_view(), name='audios'),
    path('audios/<int:pk>/', DetailAudioView.as_view(), name='detail_audio'),

    path('files/', FileView.as_view(), name='files'),
    path('files/<int:pk>/', DetailFileView.as_view(), name='detail_file'),
]