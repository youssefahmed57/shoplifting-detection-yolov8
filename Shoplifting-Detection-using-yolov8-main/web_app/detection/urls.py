from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('upload/', views.upload_video, name='upload_video'),
    path('detection/<int:pk>/', views.video_detail, name='video_detail'),
]
