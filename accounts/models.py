from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class Profile(models.Model):
    """Extended user profile for KindnessKarma."""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    full_name = models.CharField(max_length=120, blank=True)
    bio = models.TextField(max_length=500, blank=True, help_text="A short note about yourself")
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    city = models.CharField(max_length=100, blank=True)
    country = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username}'s profile"

    @property
    def display_name(self):
        return self.full_name or self.user.get_full_name() or self.user.username

    @property
    def total_points(self):
        from rewards.models import KarmaTransaction
        total = KarmaTransaction.objects.filter(user=self.user).aggregate(
            total=models.Sum('points')
        )['total']
        return total or 0

    @property
    def level(self):
        pts = self.total_points
        if pts >= 500:
            return "Kindness Legend"
        if pts >= 250:
            return "Kindness Champion"
        if pts >= 100:
            return "Kindness Explorer"
        return "Kindness Beginner"

    @property
    def level_progress(self):
        """Return (current_level_min, next_level_min, progress_percent, points_to_next)."""
        pts = self.total_points
        tiers = [
            ("Kindness Beginner", 0, 100),
            ("Kindness Explorer", 100, 250),
            ("Kindness Champion", 250, 500),
            ("Kindness Legend", 500, None),
        ]
        for name, start, end in tiers:
            if end is None or pts < end:
                if end is None:
                    return {"name": name, "start": start, "end": None, "percent": 100, "to_next": 0}
                progress = int(((pts - start) / (end - start)) * 100)
                return {"name": name, "start": start, "end": end, "percent": max(0, min(100, progress)), "to_next": end - pts}
        return {"name": "Kindness Legend", "start": 500, "end": None, "percent": 100, "to_next": 0}

    @property
    def badge_name(self):
        level = self.level
        badges = {
            "Kindness Beginner": "seedling",
            "Kindness Explorer": "compass",
            "Kindness Champion": "star",
            "Kindness Legend": "crown",
        }
        return badges.get(level, "seedling")


@receiver(post_save, sender=User)
def create_or_update_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance, full_name=instance.get_full_name())
    else:
        # Ensure profile exists for legacy users
        Profile.objects.get_or_create(user=instance)
