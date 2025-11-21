from django.db import models
from django.contrib.auth.models import User

class Game(models.Model):
    STATUS_CHOICES = [
        ('ongoing', 'En cours'),
        ('white_win', 'Victoire des Blancs'),
        ('black_win', 'Victoire des Noirs'),
        ('draw', 'Match nul'),
        ('abandoned', 'Abandonné'),
    ]
    
    player = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ongoing')
    difficulty = models.IntegerField(default=10)
    fen = models.TextField(default='rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1')
    pgn = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Partie #{self.id} - {self.get_status_display()}"

class Move(models.Model):
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='moves')
    move_number = models.IntegerField()
    san = models.CharField(max_length=10)  # Standard Algebraic Notation
    uci = models.CharField(max_length=10)  # Universal Chess Interface
    fen_after = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['move_number']
    
    def __str__(self):
        return f"Move {self.move_number}: {self.san}"

class Analysis(models.Model):
    fen = models.TextField()
    depth = models.IntegerField(default=15)
    best_move = models.CharField(max_length=10)
    evaluation = models.CharField(max_length=10)
    principal_variation = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Analysis {self.id} - {self.best_move}"

class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    game = models.ForeignKey(Game, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['user', 'game']
    
    def __str__(self):
        return f"Favori: {self.user.username} - Partie #{self.game.id}"