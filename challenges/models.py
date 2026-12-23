from django.db import models
from django.contrib.auth.models import User


class Challenge(models.Model):
    """A kindness challenge users can complete."""
    CATEGORY_CHOICES = [
        ('gratitude', 'Gratitude'),
        ('helping', 'Helping Others'),
        ('environment', 'Environment'),
        ('community', 'Community'),
        ('family', 'Family & Friends'),
        ('donation', 'Donation'),
        ('kindness', 'Random Kindness'),
    ]
    DIFFICULTY_CHOICES = [
        ('easy', 'Easy'),
        ('medium', 'Medium'),
        ('hard', 'Hard'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default='kindness')
    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_CHOICES, default='easy')
    points = models.PositiveIntegerField(default=10)
    icon = models.CharField(max_length=50, default='fa-heart', help_text="Font Awesome icon class")
    unlock_points = models.PositiveIntegerField(default=0, help_text="Minimum karma points required to unlock")
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['unlock_points', 'points', 'title']

    def __str__(self):
        return self.title

    @property
    def category_label(self):
        return dict(self.CATEGORY_CHOICES).get(self.category, self.category)

    @property
    def difficulty_label(self):
        return dict(self.DIFFICULTY_CHOICES).get(self.difficulty, self.difficulty)


class CompletedChallenge(models.Model):
    """Record of a user completing a challenge."""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='completed_challenges')
    challenge = models.ForeignKey(Challenge, on_delete=models.CASCADE, related_name='completions')
    reflection = models.TextField(blank=True, help_text="How did it feel? Share your experience.")
    location_name = models.CharField(max_length=150, blank=True, help_text="City or place (optional)")
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    completed_at = models.DateTimeField(auto_now_add=True)
    points_awarded = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['-completed_at']
        # A user can complete the same challenge only once for points,
        # but we enforce uniqueness at the application level to allow re-logging
        # without duplicate points; use unique_together for strict single completion.
        unique_together = ('user', 'challenge')

    def __str__(self):
        return f"{self.user.username} - {self.challenge.title}"
