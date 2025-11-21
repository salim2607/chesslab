from django.urls import path
from . import views

app_name = 'api'

urlpatterns = [
    # Ces vues seront implémentées dans l'étape suivante
    path('games/new_game/', views.new_game, name='new_game'),
    path('games/<int:game_id>/play_move/', views.play_move, name='play_move'),
    path('analysis/analyze_position/', views.analyze_position, name='analyze_position'),
]