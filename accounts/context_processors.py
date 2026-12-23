def user_profile_context(request):
    """Make profile/karma info available in templates."""
    if request.user.is_authenticated:
        profile = getattr(request.user, 'profile', None)
        total_points = profile.total_points if profile else 0
        level_info = profile.level_progress if profile else None
        return {
            'nav_profile': profile,
            'nav_total_points': total_points,
            'nav_level_info': level_info,
        }
    return {}
