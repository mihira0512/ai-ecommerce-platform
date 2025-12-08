from django.shortcuts import render
from django.http import JsonResponse
from shop.models import Product


def dashboard(request):
    """
    Analytics dashboard view with product statistics.
    """
    total_products = Product.objects.count()
    available_products = Product.objects.filter(available=True).count()
    top_products = list(
        Product.objects.filter(available=True)
        .order_by('-views_count')[:10]
        .values('name', 'views_count', 'price', 'rating')
    )
    
    context = {
        'total_products': total_products,
        'available_products': available_products,
        'top_products': top_products,
    }
    return render(request, 'analytics/dashboard.html', context)


def chart_data(request):
    """JSON endpoint for chart data."""
    data = list(
        Product.objects.filter(available=True)
        .order_by('-views_count')
        .values('name', 'views_count', 'price')[:20]
    )
    return JsonResponse({'data': data})
