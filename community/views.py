from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Count, Sum
from django.contrib.auth.models import User

from .models import CommunityPost, PostLike, Comment
from .forms import CommunityPostForm, CommentForm
from activities.models import KindnessActivity
from challenges.models import CompletedChallenge
from rewards.models import KarmaTransaction


def community_feed(request):
    posts = CommunityPost.objects.select_related('user', 'user__profile').annotate(
        num_likes=Count('likes', distinct=True),
        num_comments=Count('comments', distinct=True),
    )
    category = request.GET.get('category', '').strip()
    if category:
        posts = posts.filter(category=category)

    liked_ids = set()
    if request.user.is_authenticated:
        liked_ids = set(PostLike.objects.filter(user=request.user).values_list('post_id', flat=True))

    # Leaderboard: top users by karma points
    leaderboard = (
        KarmaTransaction.objects.values('user__username', 'user__id')
        .annotate(total=Sum('points'))
        .order_by('-total')[:10]
    )
    # enrich leaderboard with display names
    leaderboard_data = []
    for entry in leaderboard:
        try:
            u = User.objects.select_related('profile').get(pk=entry['user__id'])
            display = u.profile.display_name
        except Exception:
            display = entry['user__username']
        leaderboard_data.append({
            'username': entry['user__username'],
            'display_name': display,
            'total': entry['total'] or 0,
        })

    if request.method == 'POST':
        if not request.user.is_authenticated:
            messages.error(request, "Please log in to share a story.")
            return redirect('accounts:login')
        form = CommunityPostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()
            messages.success(request, "Your kindness story has been shared. Thank you for inspiring others!")
            return redirect('community:feed')
    else:
        form = CommunityPostForm()

    context = {
        'posts': posts,
        'form': form,
        'liked_ids': liked_ids,
        'leaderboard': leaderboard_data,
        'selected_category': category,
        'categories': CommunityPost._meta.get_field('category').choices if False else [
            ('gratitude', 'Gratitude'),
            ('helping', 'Helping Others'),
            ('environment', 'Environment'),
            ('community', 'Community'),
            ('family', 'Family & Friends'),
            ('donation', 'Donation'),
            ('kindness', 'Random Kindness'),
        ],
    }
    return render(request, 'community/feed.html', context)


@login_required
def post_detail(request, pk):
    post = get_object_or_404(CommunityPost.objects.select_related('user', 'user__profile'), pk=pk)
    comments = post.comments.select_related('user', 'user__profile')
    liked = PostLike.objects.filter(user=request.user, post=post).exists()

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = request.user
            comment.post = post
            comment.save()
            messages.success(request, "Your kind comment was added.")
            return redirect('community:post_detail', pk=pk)
    else:
        form = CommentForm()

    return render(request, 'community/post_detail.html', {
        'post': post,
        'comments': comments,
        'liked': liked,
        'form': form,
    })


@login_required
def toggle_like(request, pk):
    if request.method != 'POST':
        return redirect('community:feed')
    post = get_object_or_404(CommunityPost, pk=pk)
    like, created = PostLike.objects.get_or_create(user=request.user, post=post)
    if not created:
        like.delete()
        liked = False
    else:
        liked = True

    # AJAX support
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({'liked': liked, 'count': post.likes.count()})

    return redirect(request.META.get('HTTP_REFERER', 'community:feed'))


def world_map(request):
    """Public interactive map showing kindness activities around the world."""
    return render(request, 'community/world_map.html')


def map_data(request):
    """JSON endpoint for map markers."""
    # Public activity markers
    activities = KindnessActivity.objects.filter(
        is_public=True,
        latitude__isnull=False,
        longitude__isnull=False,
    ).select_related('user').order_by('-created_at')[:200]

    markers = []
    for a in activities:
        markers.append({
            'title': a.title,
            'description': a.description[:180],
            'category': a.category,
            'category_label': a.category_label,
            'location': a.location_name,
            'lat': a.latitude,
            'lng': a.longitude,
            'user': a.user.username,
            'date': a.activity_date.strftime('%b %d, %Y'),
        })

    # Also include completed challenges with locations
    completions = CompletedChallenge.objects.filter(
        latitude__isnull=False,
        longitude__isnull=False,
    ).select_related('user', 'challenge').order_by('-completed_at')[:100]
    for c in completions:
        markers.append({
            'title': c.challenge.title,
            'description': (c.reflection or c.challenge.description)[:180],
            'category': c.challenge.category,
            'category_label': c.challenge.category_label,
            'location': c.location_name,
            'lat': c.latitude,
            'lng': c.longitude,
            'user': c.user.username,
            'date': c.completed_at.strftime('%b %d, %Y'),
        })

    # Stats
    stats = {
        'total_acts': KindnessActivity.objects.filter(is_public=True).count() + CompletedChallenge.objects.count(),
        'countries': KindnessActivity.objects.exclude(location_name='').values('location_name').distinct().count(),
        'people': User.objects.count(),
    }
    return JsonResponse({'markers': markers, 'stats': stats})
