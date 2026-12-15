from django.urls import path
from .views import (
    HomeView,
    PhotoView,

)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('photos/', PhotoView.as_view(), name='photos'),
]