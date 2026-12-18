from django.urls import path
from .views import (
    HomeView,
    PhotoView,
    VideoView,
    AudioView,
    FileView,

)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('photos/', PhotoView.as_view(), name='photos'),

    path('videos/', VideoView.as_view(), name='videos'),

    path('audios/', AudioView.as_view(), name='audios'),

    path('files/', FileView.as_view(), name='files'),
]