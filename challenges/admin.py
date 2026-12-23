from django.contrib import admin
from .models import Challenge, CompletedChallenge


@admin.register(Challenge)
class ChallengeAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'difficulty', 'points', 'unlock_points', 'is_featured', 'is_active')
    list_filter = ('category', 'difficulty', 'is_featured', 'is_active')
    search_fields = ('title', 'description')


@admin.register(CompletedChallenge)
class CompletedChallengeAdmin(admin.ModelAdmin):
    list_display = ('user', 'challenge', 'points_awarded', 'completed_at')
    list_filter = ('completed_at',)
    search_fields = ('user__username', 'challenge__title')
