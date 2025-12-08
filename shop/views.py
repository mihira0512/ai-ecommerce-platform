from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse, HttpResponseBadRequest
from django.db.models import F
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Category, Product
from cart.forms import CartAddProductForm

def product_list(request, category_slug=None):
	category = None
	categories = Category.objects.all()
	products = Product.objects.filter(available=True)
	if category_slug:
		category = get_object_or_404(Category, slug=category_slug)
		products = Product.objects.filter(category=category)

	context = {
		'category': category,
		'categories': categories,
		'products': products
	}
	return render(request, 'shop/product/list.html', context)


def product_detail(request, id, slug):
	product = get_object_or_404(Product, id=id, slug=slug, available=True)
	# Increment views count
	Product.objects.filter(id=id).update(views_count=F('views_count') + 1)
	product.refresh_from_db()
	cart_product_form = CartAddProductForm()
	context = {
		'product': product,
		'cart_product_form': cart_product_form
	}
	return render(request, 'shop/product/detail.html', context)


def parse_filter_params(params):
	"""
	Helper function to parse and apply filter parameters to Product queryset.
	Supports: price_min, price_max, tag, color, rating, sort
	"""
	q = Product.objects.filter(available=True)
	
	price_min = params.get('price_min')
	price_max = params.get('price_max')
	tag = params.get('tag')
	color = params.get('color')
	min_rating = params.get('rating')
	sort = params.get('sort')
	
	if price_min:
		try:
			q = q.filter(price__gte=float(price_min))
		except (ValueError, TypeError):
			pass
	
	if price_max:
		try:
			q = q.filter(price__lte=float(price_max))
		except (ValueError, TypeError):
			pass
	
	if tag:
		# For TextField JSON, use contains for SQLite
		q = q.filter(tags_json__contains=f'"{tag}"')
	
	if color:
		# For TextField JSON, use contains for SQLite
		q = q.filter(colors_json__contains=f'"{color}"')
	
	if min_rating:
		try:
			q = q.filter(rating__gte=float(min_rating))
		except (ValueError, TypeError):
			pass
	
	if sort:
		if sort == 'price_asc':
			q = q.order_by('price')
		elif sort == 'price_desc':
			q = q.order_by('-price')
		elif sort == 'newest':
			q = q.order_by('-created_at')
		elif sort == 'popular':
			q = q.order_by('-views_count')
	else:
		q = q.order_by('-created_at')
	
	return q


def filter_products_api(request):
	"""
	AJAX endpoint for filtering products.
	Accepts GET parameters: price_min, price_max, tag, color, rating, sort
	Returns JSON with matching products.
	"""
	params = request.GET
	qs = parse_filter_params(params)
	products = []
	
	for p in qs[:200]:
		products.append({
			'id': p.id,
			'title': p.name,
			'slug': p.slug,
			'price': float(p.price),
			'image': p.image.url if p.image else '',
			'rating': p.rating,
			'tags': p.tags,
			'colors': p.colors,
			'url': p.get_absolute_url(),
		})
	
	return JsonResponse({'products': products})


def ai_search_products(request):
	"""
	AI search endpoint: accepts GET?q=...
	Uses NLP interpreter to convert natural language to filter params.
	"""
	q = request.GET.get('q', '').strip()
	if not q:
		return HttpResponseBadRequest(json.dumps({'error': 'Missing query'}), content_type='application/json')
	
	try:
		from ai_assistant.services.nlp_engine import interpret_query
		filter_params = interpret_query(q)
	except ImportError:
		filter_params = {}
	
	qs = parse_filter_params(filter_params)
	results = []
	
	for p in qs[:50]:
		results.append({
			'title': p.name,
			'price': float(p.price),
			'image': p.image.url if p.image else '',
			'url': p.get_absolute_url(),
		})
	
	speech = f"I found {len(results)} items for your search: {q}. Showing top results."
	return JsonResponse({'speech': speech, 'products': results})


@csrf_exempt
def assistant_action(request):
	"""
	VAPI webhook endpoint.
	Accepts POST JSON: { query, max_price, color, tag, sort }
	Returns: { speech, products }
	"""
	if request.method != 'POST':
		return HttpResponseBadRequest(json.dumps({'error': 'POST required'}), content_type='application/json')
	
	try:
		payload = json.loads(request.body.decode('utf-8'))
	except Exception as e:
		return HttpResponseBadRequest(json.dumps({'error': 'Invalid JSON'}), content_type='application/json')
	
	# If there's a free-text query, interpret it
	query = payload.get('query', '')
	filters = {k: v for k, v in payload.items() if k != 'query'}
	
	if query:
		try:
			from ai_assistant.services.nlp_engine import interpret_query
			interpreted = interpret_query(query)
			filters.update(interpreted)
		except ImportError:
			pass
	
	# Apply filters to queryset
	qs = parse_filter_params(filters)
	products = []
	
	for p in qs[:20]:
		products.append({
			'title': p.name,
			'price': float(p.price),
			'url': p.get_absolute_url(),
			'image': p.image.url if p.image else '',
		})
	
	speech = f"I found {len(products)} items matching your request."
	return JsonResponse({'speech': speech, 'products': products})