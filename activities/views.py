from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q

from .models import KindnessActivity
from .forms import KindnessActivityForm
from rewards.models import KarmaTransaction


@login_required
def activity_list(request):
    activities = KindnessActivity.objects.filter(user=request.user)
    query = request.GET.get('q', '').strip()
    category = request.GET.get('category', '').strip()

    if query:
        activities = activities.filter(Q(title__icontains=query) | Q(description__icontains=query))
    if category:
        activities = activities.filter(category=category)

    context = {
        'activities': activities,
        'query': query,
        'selected_category': category,
        'categories': KindnessActivity.CATEGORY_CHOICES,
    }
    return render(request, 'activities/activity_list.html', context)


@login_required
def activity_create(request):
    if request.method == 'POST':
        form = KindnessActivityForm(request.POST)
        if form.is_valid():
            activity = form.save(commit=False)
            activity.user = request.user
            activity.save()

            # Small karma bonus for logging a personal activity (5 pts), once per activity
            KarmaTransaction.objects.create(
                user=request.user,
                points=5,
                source='activity',
                description=f"Logged activity: {activity.title}",
            )

            # sync achievements
            from accounts.views import _sync_achievements
            _sync_achievements(request.user, request.user.profile.total_points)

            messages.success(request, "Your kindness activity was logged! +5 Karma Points for taking the time to reflect.")
            return redirect('activities:list')
    else:
        from django.utils import timezone
        form = KindnessActivityForm(initial={'activity_date': timezone.localdate()})
    return render(request, 'activities/activity_form.html', {'form': form, 'mode': 'add'})


@login_required
def activity_edit(request, pk):
    activity = get_object_or_404(KindnessActivity, pk=pk, user=request.user)
    if request.method == 'POST':
        form = KindnessActivityForm(request.POST, instance=activity)
        if form.is_valid():
            form.save()
            messages.success(request, "Activity updated.")
            return redirect('activities:list')
    else:
        form = KindnessActivityForm(instance=activity)
    return render(request, 'activities/activity_form.html', {'form': form, 'mode': 'edit', 'activity': activity})


@login_required
def activity_delete(request, pk):
    activity = get_object_or_404(KindnessActivity, pk=pk, user=request.user)
    if request.method == 'POST':
        activity.delete()
        messages.success(request, "Activity deleted.")
        return redirect('activities:list')
    return render(request, 'activities/activity_confirm_delete.html', {'activity': activity})
