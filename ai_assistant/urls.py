from django.urls import path
from . import views

app_name = 'ai_assistant'

urlpatterns = [
    path('vapi-webhook/', views.vapi_webhook, name='vapi_webhook'),
]
