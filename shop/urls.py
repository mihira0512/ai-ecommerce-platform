from django.conf.urls import url
from django.urls import path
from . import views

app_name = 'shop'

urlpatterns = [
    url(r'^$', views.product_list, name='product_list'),
    url(r'^(?P<category_slug>[-\w]+)/$',
        views.product_list, name='product_list_by_category'),
    url(r'^(?P<id>\d+)/(?P<slug>[-\w]+)/$',
        views.product_detail, name='product_detail'),
    
    # API endpoints for filtering and AI
    path('api/ai-search/', views.ai_search_products, name='ai_search_products'),
    path('api/assistant/', views.assistant_action, name='assistant_action'),
    path('api/filter-products/', views.filter_products_api, name='filter_products_api'),
]