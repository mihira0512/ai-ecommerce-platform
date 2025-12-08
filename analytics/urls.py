from django.urls import path
from . import views

app_name = 'analytics'

urlpatterns = [
    path('', views.dashboard, name='analytics_dashboard'),
    path('chart-data/', views.chart_data, name='analytics_chart_data'),
]
