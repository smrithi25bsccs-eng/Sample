from django.db import models
from django.contrib.auth.models import User


class KindnessActivity(models.Model):
    """A kindness activity logged by a user (can be independent of challenges)."""
    CATEGORY_CHOICES = [
        ('gratitude', 'Gratitude'),
        ('helping', 'Helping Others'),
        ('environment', 'Environment'),
        ('community', 'Community'),
        ('family', 'Family & Friends'),
        ('donation', 'Donation'),
        ('kindness', 'Random Kindness'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='kindness_activities')
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default='kindness')
    activity_date = models.DateField()
    location_name = models.CharField(max_length=150, blank=True, help_text="City or place (optional)")
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    is_public = models.BooleanField(default=True, help_text="Show on the community map/feed")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-activity_date', '-created_at']
        verbose_name_plural = "Kindness activities"

    def __str__(self):
        return f"{self.title} ({self.user.username})"

    @property
    def category_label(self):
        return dict(self.CATEGORY_CHOICES).get(self.category, self.category)
