from django.contrib import admin
from .models import KarmaTransaction, Achievement, UserAchievement


@admin.register(KarmaTransaction)
class KarmaTransactionAdmin(admin.ModelAdmin):
    list_display = ('user', 'points', 'source', 'description', 'created_at')
    list_filter = ('source',)
    search_fields = ('user__username', 'description')


@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ('name', 'min_points', 'icon', 'color')


@admin.register(UserAchievement)
class UserAchievementAdmin(admin.ModelAdmin):
    list_display = ('user', 'achievement', 'earned_at')
