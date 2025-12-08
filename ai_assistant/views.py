import json
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse, HttpResponseBadRequest
from .services.vapi import process_vapi_request


@csrf_exempt
def vapi_webhook(request):
    """
    VAPI webhook endpoint for voice assistant integration.
    Accepts POST with query and filter parameters.
    """
    if request.method != 'POST':
        return HttpResponseBadRequest(json.dumps({'error': 'POST required'}), 
                                     content_type='application/json')
    try:
        payload = json.loads(request.body.decode('utf-8'))
    except Exception as e:
        return HttpResponseBadRequest(json.dumps({'error': 'Invalid JSON'}), 
                                     content_type='application/json')
    
    res = process_vapi_request(payload)
    return JsonResponse(res)
