from django.urls import path
from . import views

app_name = 'chess_app'

urlpatterns = [
    path('', views.home, name='home'),
    path('play/', views.play, name='play'),
    path('analyze/', views.analyze, name='analyze'),
    path('favorites/', views.favorites, name='favorites'),
    path('game/<int:game_id>/', views.game_detail, name='game_detail'),
    path('toggle-favorite/', views.toggle_favorite, name='toggle_favorite'),
]