"""
URL configuration for KindnessKarma.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from accounts.views import home, privacy_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('privacy/', privacy_view, name='privacy'),
    path('accounts/', include('accounts.urls')),
    path('challenges/', include('challenges.urls')),
    path('activities/', include('activities.urls')),
    path('rewards/', include('rewards.urls')),
    path('community/', include('community.urls')),
]

# Serve media/static files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])

handler404 = 'kindnesskarma.views.custom_404'
