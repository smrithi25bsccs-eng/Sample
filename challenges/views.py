from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.utils import timezone

from .models import Challenge, CompletedChallenge
from .forms import CompleteChallengeForm
from rewards.models import KarmaTransaction



def challenge_list(request):
    """Browse all challenges with search/filter."""
    challenges = Challenge.objects.filter(is_active=True)
    query = request.GET.get('q', '').strip()
    category = request.GET.get('category', '').strip()
    difficulty = request.GET.get('difficulty', '').strip()
    status = request.GET.get('status', '').strip()

    if query:
        challenges = challenges.filter(Q(title__icontains=query) | Q(description__icontains=query))
    if category:
        challenges = challenges.filter(category=category)
    if difficulty:
        challenges = challenges.filter(difficulty=difficulty)

    completed_ids = set()
    user_points = 0
    if request.user.is_authenticated:
        completed_ids = set(
            CompletedChallenge.objects.filter(user=request.user).values_list('challenge_id', flat=True)
        )
        user_points = request.user.profile.total_points
        if status == 'completed':
            challenges = challenges.filter(id__in=completed_ids)
        elif status == 'pending':
            challenges = challenges.exclude(id__in=completed_ids)

    # annotate lock status
    challenge_list_data = []
    for c in challenges:
        challenge_list_data.append({
            'obj': c,
            'completed': c.id in completed_ids,
            'locked': c.unlock_points > user_points,
        })

    context = {
        'challenges': challenge_list_data,
        'query': query,
        'selected_category': category,
        'selected_difficulty': difficulty,
        'selected_status': status,
        'categories': Challenge.CATEGORY_CHOICES,
        'difficulties': Challenge.DIFFICULTY_CHOICES,
    }
    return render(request, 'challenges/challenge_list.html', context)


@login_required
def challenge_detail(request, pk):
    challenge = get_object_or_404(Challenge, pk=pk, is_active=True)
    user_points = request.user.profile.total_points
    locked = challenge.unlock_points > user_points
    completed = CompletedChallenge.objects.filter(user=request.user, challenge=challenge).first()

    if request.method == 'POST':
        if locked:
            messages.error(request, f"This challenge unlocks at {challenge.unlock_points} Karma Points. Keep going!")
            return redirect('challenges:detail', pk=pk)
        if completed:
            messages.info(request, "You've already completed this challenge. Your kindness still counts!")
            return redirect('challenges:detail', pk=pk)

        form = CompleteChallengeForm(request.POST)
        if form.is_valid():
            completion = form.save(commit=False)
            completion.user = request.user
            completion.challenge = challenge
            completion.points_awarded = challenge.points
            completion.completed_at = timezone.now()
            completion.save()

            # Award points (prevent duplicates via unique_together on completion)
            KarmaTransaction.objects.create(
                user=request.user,
                points=challenge.points,
                source='challenge',
                description=f"Completed: {challenge.title}",
                challenge_id=challenge.id,
            )

            # (We keep challenge completions separate from the personal activity log.
            # Completed challenges with a location still appear on the world map.)

            # sync achievements
            from accounts.views import _sync_achievements
            _sync_achievements(request.user, request.user.profile.total_points)

            messages.success(request, f"Beautiful! You earned +{challenge.points} Karma Points for completing '{challenge.title}'.")
            return redirect('challenges:detail', pk=pk)
    else:
        form = CompleteChallengeForm()

    context = {
        'challenge': challenge,
        'locked': locked,
        'completed': completed,
        'form': form,
        'user_points': user_points,
    }
    return render(request, 'challenges/challenge_detail.html', context)


@login_required
def my_challenges(request):
    completed = CompletedChallenge.objects.filter(user=request.user).select_related('challenge')
    completed_ids = completed.values_list('challenge_id', flat=True)
    pending = Challenge.objects.filter(is_active=True).exclude(id__in=completed_ids)
    return render(request, 'challenges/my_challenges.html', {
        'completed': completed,
        'pending': pending,
    })
