from datetime import timedelta
import json

from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from django.db.models import Sum, Count
from django.utils import timezone

from .forms import SignUpForm, LoginForm, ProfileForm
from challenges.models import Challenge, CompletedChallenge
from activities.models import KindnessActivity
from rewards.models import KarmaTransaction, Achievement, UserAchievement
from community.models import CommunityPost


PRIVACY_VERSION = '1.0.3'
PRIVACY_DATE = '23 December 2026'


def privacy_view(request):
    """Latest version of the KindnessKarma Privacy Policy."""
    return render(request, 'privacy.html', {
        'policy_version': PRIVACY_VERSION,
        'policy_date': PRIVACY_DATE,
    })


def home(request):
    """Public landing page."""
    if request.user.is_authenticated:
        # Show landing but also allow; keep home accessible
        pass
    featured_challenges = Challenge.objects.filter(is_active=True, is_featured=True)[:3]
    if not featured_challenges:
        featured_challenges = Challenge.objects.filter(is_active=True)[:3]

    total_users = User.objects.count()
    total_acts = CompletedChallenge.objects.count() + KindnessActivity.objects.count()
    total_points = KarmaTransaction.objects.aggregate(total=Sum('points'))['total'] or 0
    total_cities = (
        KindnessActivity.objects.exclude(location_name='')
        .values('location_name').distinct().count()
    )

    context = {
        'featured_challenges': featured_challenges,
        'stats': {
            'users': total_users,
            'acts': total_acts,
            'points': total_points,
            'cities': max(total_cities, 12),  # floor for nice display on fresh install
        }
    }
    return render(request, 'home.html', context)


def signup_view(request):
    if request.user.is_authenticated:
        return redirect('accounts:dashboard')
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if request.POST.get('agree_privacy') != 'on':
            messages.error(request, f"Please agree to the Privacy Policy (v{PRIVACY_VERSION}) to create an account.")
        elif form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f"Welcome to KindnessKarma, {user.profile.display_name}! Your kindness journey starts now.")
            return redirect('accounts:dashboard')
    else:
        form = SignUpForm()
    return render(request, 'accounts/signup.html', {
        'form': form,
        'privacy_version': PRIVACY_VERSION,
    })


def login_view(request):
    if request.user.is_authenticated:
        return redirect('accounts:dashboard')
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome back, {user.profile.display_name}!")
            next_url = request.GET.get('next') or 'accounts:dashboard'
            return redirect(next_url)
    else:
        form = LoginForm()
    return render(request, 'accounts/login.html', {'form': form})


def logout_view(request):
    if request.method == 'POST':
        logout(request)
        messages.info(request, "You've been logged out. Keep spreading kindness!")
    return redirect('home')


@login_required
def dashboard(request):
    profile = request.user.profile
    total_points = profile.total_points
    level_info = profile.level_progress

    # Today's challenge: deterministic pick based on day of year
    today = timezone.localdate()
    available = Challenge.objects.filter(is_active=True, unlock_points__lte=total_points)
    completed_ids = set(
        CompletedChallenge.objects.filter(user=request.user).values_list('challenge_id', flat=True)
    )
    pending = available.exclude(id__in=completed_ids)
    todays_challenge = None
    if pending.exists():
        idx = today.timetuple().tm_yday % pending.count()
        todays_challenge = pending[idx]
    elif available.exists():
        # all done - show any
        idx = today.timetuple().tm_yday % available.count()
        todays_challenge = available[idx]

    completed_count = CompletedChallenge.objects.filter(user=request.user).count()
    recent_activities = KindnessActivity.objects.filter(user=request.user)[:5]
    recent_completions = CompletedChallenge.objects.filter(user=request.user).select_related('challenge')[:5]

    # weekly progress (last 7 days)
    week_start = today - timedelta(days=6)
    weekly_completions = CompletedChallenge.objects.filter(
        user=request.user, completed_at__date__gte=week_start
    ).count()
    weekly_activities = KindnessActivity.objects.filter(
        user=request.user, activity_date__gte=week_start
    ).count()
    weekly_total = weekly_completions + weekly_activities
    weekly_goal = 7
    weekly_percent = min(100, int((weekly_total / weekly_goal) * 100))

    # daily completion status for chart (last 7 days)
    daily_labels = []
    daily_counts = []
    for i in range(6, -1, -1):
        day = today - timedelta(days=i)
        daily_labels.append(day.strftime('%a'))
        count = CompletedChallenge.objects.filter(user=request.user, completed_at__date=day).count()
        count += KindnessActivity.objects.filter(user=request.user, activity_date=day).count()
        daily_counts.append(count)

    # community stats
    community_acts = CompletedChallenge.objects.count() + KindnessActivity.objects.count()
    community_members = User.objects.count()

    # check/award level achievements
    _sync_achievements(request.user, total_points)

    recent_badges = UserAchievement.objects.filter(user=request.user).select_related('achievement')[:4]

    context = {
        'profile': profile,
        'total_points': total_points,
        'level_info': level_info,
        'todays_challenge': todays_challenge,
        'todays_completed': todays_challenge.id in completed_ids if todays_challenge else False,
        'completed_count': completed_count,
        'recent_activities': recent_activities,
        'recent_completions': recent_completions,
        'weekly_total': weekly_total,
        'weekly_goal': weekly_goal,
        'weekly_percent': weekly_percent,
        'daily_labels': json.dumps(daily_labels),
        'daily_counts': json.dumps(daily_counts),
        'community_acts': community_acts,
        'community_members': community_members,
        'recent_badges': recent_badges,
    }
    return render(request, 'accounts/dashboard.html', context)


@login_required
def profile_view(request):
    profile = request.user.profile
    total_points = profile.total_points
    level_info = profile.level_progress
    completed_count = CompletedChallenge.objects.filter(user=request.user).count()
    activities_count = KindnessActivity.objects.filter(user=request.user).count()
    recent_activities = KindnessActivity.objects.filter(user=request.user)[:5]
    recent_completions = CompletedChallenge.objects.filter(user=request.user).select_related('challenge')[:5]
    badges = UserAchievement.objects.filter(user=request.user).select_related('achievement')
    posts_count = CommunityPost.objects.filter(user=request.user).count()

    context = {
        'profile': profile,
        'total_points': total_points,
        'level_info': level_info,
        'completed_count': completed_count,
        'activities_count': activities_count,
        'recent_activities': recent_activities,
        'recent_completions': recent_completions,
        'badges': badges,
        'posts_count': posts_count,
    }
    return render(request, 'accounts/profile.html', context)


@login_required
def edit_profile(request):
    profile = request.user.profile
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Your profile has been updated.")
            return redirect('accounts:profile')
    else:
        form = ProfileForm(instance=profile, user=request.user)
    return render(request, 'accounts/edit_profile.html', {'form': form, 'profile': profile})


def _sync_achievements(user, total_points):
    """Award any achievements the user qualifies for but hasn't received."""
    earned_ids = set(UserAchievement.objects.filter(user=user).values_list('achievement_id', flat=True))
    for ach in Achievement.objects.filter(min_points__lte=total_points):
        if ach.id not in earned_ids:
            UserAchievement.objects.get_or_create(user=user, achievement=ach)
