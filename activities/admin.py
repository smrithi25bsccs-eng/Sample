from django.contrib import admin
from .models import KindnessActivity


@admin.register(KindnessActivity)
class KindnessActivityAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'category', 'activity_date', 'location_name', 'is_public')
    list_filter = ('category', 'is_public', 'activity_date')
    search_fields = ('title', 'description', 'user__username')
