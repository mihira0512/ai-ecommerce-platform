from django.shortcuts import render
from django.http import JsonResponse
from shop.models import Product


def scan_page(request):
    """Display camera scan page."""
    return render(request, 'camera_module/scan.html')


def recognize_frame(request):
    """
    Minimal placeholder: accepts POST with 'label' parameter (for prototyping).
    Return top matches.
    """
    label = request.POST.get('label')
    if not label:
        return JsonResponse({'error': 'label missing'}, status=400)
    
    # simple match by tag/title - use contains for TextField JSON
    qs = Product.objects.filter(tags_json__contains=f'"{label}"')[:10]
    products = [{'title': p.name, 'price': float(p.price), 'url': p.get_absolute_url()} for p in qs]
    return JsonResponse({'products': products})
