from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from .models import KarmaTransaction, Achievement, UserAchievement
from accounts.views import _sync_achievements


@login_required
def rewards_home(request):
    profile = request.user.profile
    total_points = profile.total_points
    level_info = profile.level_progress

    # Ensure achievements are in sync
    _sync_achievements(request.user, total_points)

    transactions = KarmaTransaction.objects.filter(user=request.user)[:20]
    earned = UserAchievement.objects.filter(user=request.user).select_related('achievement')
    earned_ids = set(earned.values_list('achievement_id', flat=True))
    all_achievements = Achievement.objects.all()

    achievement_cards = []
    for a in all_achievements:
        achievement_cards.append({
            'obj': a,
            'earned': a.id in earned_ids,
        })

    # next milestones
    milestones = [
        {'points': 100, 'label': 'Unlock Explorer challenges', 'reward': 'Kindness Explorer badge'},
        {'points': 250, 'label': 'Unlock Champion challenges', 'reward': 'Kindness Champion badge'},
        {'points': 500, 'label': 'Reach the highest tier', 'reward': 'Kindness Legend badge'},
    ]
    for m in milestones:
        m['reached'] = total_points >= m['points']

    context = {
        'profile': profile,
        'total_points': total_points,
        'level_info': level_info,
        'transactions': transactions,
        'achievement_cards': achievement_cards,
        'milestones': milestones,
    }
    return render(request, 'rewards/rewards.html', context)
