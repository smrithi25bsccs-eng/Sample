from django.db import models
from django.contrib.auth.models import User


class CommunityPost(models.Model):
    """A kindness story shared with the community."""
    CATEGORY_CHOICES = [
        ('gratitude', 'Gratitude'),
        ('helping', 'Helping Others'),
        ('environment', 'Environment'),
        ('community', 'Community'),
        ('family', 'Family & Friends'),
        ('donation', 'Donation'),
        ('kindness', 'Random Kindness'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='community_posts')
    title = models.CharField(max_length=200)
    story = models.TextField()
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default='kindness')
    location_name = models.CharField(max_length=150, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    @property
    def like_count(self):
        return self.likes.count()

    @property
    def comment_count(self):
        return self.comments.count()


class PostLike(models.Model):
    """A like on a community post (one per user per post)."""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='post_likes')
    post = models.ForeignKey(CommunityPost, on_delete=models.CASCADE, related_name='likes')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'post')

    def __str__(self):
        return f"{self.user.username} likes {self.post_id}"


class Comment(models.Model):
    """A positive comment on a community post."""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
    post = models.ForeignKey(CommunityPost, on_delete=models.CASCADE, related_name='comments')
    text = models.TextField(max_length=500)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f"Comment by {self.user.username} on {self.post_id}"
