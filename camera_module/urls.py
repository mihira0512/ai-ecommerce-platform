from django.urls import path
from . import views

app_name = 'camera_module'

urlpatterns = [
    path('scan/', views.scan_page, name='camera_scan'),
    path('recognize/', views.recognize_frame, name='recognize_frame'),
]
