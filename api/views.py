from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

@csrf_exempt
def new_game(request):
    """Vue factice pour créer une nouvelle partie - sera implémentée plus tard"""
    return JsonResponse({
        'error': 'Fonctionnalité non implémentée',
        'message': 'Cette fonctionnalité sera disponible dans l\'étape suivante'
    }, status=501)

@csrf_exempt
def play_move(request, game_id):
    """Vue factice pour jouer un coup - sera implémentée plus tard"""
    return JsonResponse({
        'error': 'Fonctionnalité non implémentée', 
        'message': 'Cette fonctionnalité sera disponible dans l\'étape suivante'
    }, status=501)

@csrf_exempt
def analyze_position(request):
    """Vue factice pour analyser une position - sera implémentée plus tard"""
    return JsonResponse({
        'error': 'Fonctionnalité non implémentée',
        'message': 'Cette fonctionnalité sera disponible dans l\'étape suivante'
    }, status=501)