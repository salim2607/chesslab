from django.contrib import admin
from .models import Game, Move, Analysis, Favorite

class MoveInline(admin.TabularInline):
    model = Move
    fields = ['move_number', 'san', 'uci', 'fen_after']
    readonly_fields = ['move_number', 'san', 'uci', 'fen_after', 'created_at']
    extra = 0
    can_delete = False

@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    inlines = [MoveInline]
    list_display = ['id', 'player', 'status', 'difficulty', 'created_at']
    list_filter = ['status', 'difficulty', 'created_at']
    search_fields = ['id', 'player__username', 'pgn']
    readonly_fields = ['created_at', 'updated_at']

@admin.register(Move)
class MoveAdmin(admin.ModelAdmin):
    list_display = ['game', 'move_number', 'san', 'uci', 'created_at']
    list_filter = ['game', 'created_at']
    search_fields = ['san', 'uci', 'fen_after']
    readonly_fields = ['game', 'move_number', 'san', 'uci', 'fen_after', 'created_at']

@admin.register(Analysis)
class AnalysisAdmin(admin.ModelAdmin):
    list_display = ['id', 'evaluation', 'depth', 'best_move', 'created_at']
    list_filter = ['depth', 'created_at']
    search_fields = ['fen', 'best_move', 'principal_variation']
    readonly_fields = ['created_at']

@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ['user', 'game', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__username', 'game__id']
    readonly_fields = ['created_at']