from django.db import models
from django.contrib.auth.models import User


class KarmaTransaction(models.Model):
    """Records points earned (or adjusted) for a user."""
    SOURCE_CHOICES = [
        ('challenge', 'Challenge Completion'),
        ('activity', 'Activity Logged'),
        ('bonus', 'Bonus'),
        ('admin', 'Admin Adjustment'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='karma_transactions')
    points = models.IntegerField()
    source = models.CharField(max_length=20, choices=SOURCE_CHOICES, default='challenge')
    description = models.CharField(max_length=255)
    # Optional link to a challenge completion (stored as id to avoid tight coupling)
    challenge_id = models.PositiveIntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        sign = '+' if self.points >= 0 else ''
        return f"{self.user.username}: {sign}{self.points} ({self.source})"


class Achievement(models.Model):
    """A badge/achievement a user can earn."""
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    icon = models.CharField(max_length=50, default='fa-award')
    min_points = models.PositiveIntegerField(default=0)
    color = models.CharField(max_length=20, default='#6bbf59')

    class Meta:
        ordering = ['min_points']

    def __str__(self):
        return self.name


class UserAchievement(models.Model):
    """Tracks which achievements a user has earned."""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_achievements')
    achievement = models.ForeignKey(Achievement, on_delete=models.CASCADE, related_name='earned_by')
    earned_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'achievement')
        ordering = ['-earned_at']

    def __str__(self):
        return f"{self.user.username} - {self.achievement.name}"
