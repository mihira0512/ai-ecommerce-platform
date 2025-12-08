from shop.models import Product


def process_vapi_request(payload):
    """
    Process VAPI webhook request and return products.
    
    payload example:
    { "query": "red shoes under 2000", "max_price": 2000, "color":"red" }
    
    Returns a structured dict with speech and products.
    """
    q = payload.get('query', '')
    max_price = payload.get('max_price')
    color = payload.get('color')
    tag = payload.get('tag')
    
    qs = Product.objects.filter(available=True)
    
    if max_price:
        try:
            qs = qs.filter(price__lte=float(max_price))
        except (ValueError, TypeError):
            pass
    
    if color:
        qs = qs.filter(colors_json__contains=f'"{color}"')
    
    if tag:
        qs = qs.filter(tags_json__contains=f'"{tag}"')
    
    if q and not (color or tag or max_price):
        # fallback: simple title icontains
        qs = qs.filter(name__icontains=q)
    
    products = [{
        'name': p.name,
        'price': float(p.price),
        'image': p.image.url if p.image else '',
        'url': p.get_absolute_url()
    } for p in qs[:12]]
    
    speech = f"I found {len(products)} items that match your request."
    return {'speech': speech, 'products': products}
