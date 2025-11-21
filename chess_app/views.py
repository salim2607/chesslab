from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Game, Favorite, Move

def home(request):
    """Page d'accueil avec les dernières parties"""
    games = Game.objects.all().order_by('-created_at')[:10]
    total_games = Game.objects.count()
    
    # Marquer les parties favorites pour l'utilisateur connecté
    if request.user.is_authenticated:
        favorite_game_ids = Favorite.objects.filter(
            user=request.user
        ).values_list('game_id', flat=True)
        for game in games:
            game.is_favorite = game.id in favorite_game_ids
    
    context = {
        'games': games,
        'total_games': total_games,
    }
    return render(request, 'chess_app/home.html', context)

def game_detail(request, game_id):
    """Détail d'une partie avec tous les coups"""
    game = get_object_or_404(Game, id=game_id)
    moves = game.moves.all().order_by('move_number')
    
    # Organiser les coups par paires (blancs, noirs)
    move_pairs = []
    i = 0
    while i < len(moves):
        white_move = moves[i] if i < len(moves) else None
        black_move = moves[i + 1] if i + 1 < len(moves) else None
        if white_move or black_move:
            move_pairs.append({
                'white': white_move,
                'black': black_move
            })
        i += 2
    
    # Vérifier si la partie est en favoris pour l'utilisateur connecté
    is_favorite = False
    if request.user.is_authenticated:
        is_favorite = Favorite.objects.filter(user=request.user, game=game).exists()
    
    context = {
        'game': game,
        'moves': moves,
        'move_pairs': move_pairs,
        'is_favorite': is_favorite,
    }
    return render(request, 'chess_app/game_detail.html', context)

def play(request):
    """Interface de jeu contre Stockfish"""
    return render(request, 'chess_app/play.html')

def analyze(request):
    """Interface d'analyse de position"""
    return render(request, 'chess_app/analyze.html')

@login_required
def favorites(request):
    """Liste des parties favorites de l'utilisateur"""
    favorites = Favorite.objects.filter(user=request.user).select_related('game')
    favorite_games = [fav.game for fav in favorites]
    
    context = {
        'favorite_games': favorite_games,
    }
    return render(request, 'chess_app/favorites.html', context)

@login_required
@csrf_exempt
def toggle_favorite(request):
    """Ajoute ou retire une partie des favoris"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            game_id = data.get('game_id')
            game = get_object_or_404(Game, id=game_id)
            
            favorite, created = Favorite.objects.get_or_create(
                user=request.user,
                game=game
            )
            
            if not created:
                favorite.delete()
                is_favorite = False
                message = 'Partie retirée des favoris.'
            else:
                is_favorite = True
                message = 'Partie ajoutée aux favoris.'
            
            return JsonResponse({
                'success': True,
                'is_favorite': is_favorite,
                'message': message
            })
            
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': str(e)
            }, status=400)
    
    return JsonResponse({'error': 'Méthode non autorisée'}, status=405)