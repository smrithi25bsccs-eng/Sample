from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta
import random

from challenges.models import Challenge, CompletedChallenge
from activities.models import KindnessActivity
from rewards.models import KarmaTransaction, Achievement
from community.models import CommunityPost


class Command(BaseCommand):
    help = 'Seed the database with sample challenges, achievements, and demo content.'

    def handle(self, *args, **options):
        self.stdout.write('Seeding KindnessKarma demo data...')
        self.create_achievements()
        self.create_challenges()
        self.create_demo_content()
        self.stdout.write(self.style.SUCCESS('Demo data seeded successfully.'))

    def create_achievements(self):
        achievements = [
            {'name': 'Kindness Beginner', 'description': 'Started your kindness journey. Welcome!', 'icon': 'fa-seedling', 'min_points': 0, 'color': '#7abf8a'},
            {'name': 'Kindness Explorer', 'description': 'Earned 100 Karma Points by spreading kindness.', 'icon': 'fa-compass', 'min_points': 100, 'color': '#5aaed6'},
            {'name': 'Kindness Champion', 'description': 'Earned 250 Karma Points. You inspire others!', 'icon': 'fa-star', 'min_points': 250, 'color': '#f2b84b'},
            {'name': 'Kindness Legend', 'description': 'Earned 500+ Karma Points. A true kindness hero.', 'icon': 'fa-crown', 'min_points': 500, 'color': '#f28b5b'},
            {'name': 'First Step', 'description': 'Completed your very first kindness challenge.', 'icon': 'fa-shoe-prints', 'min_points': 10, 'color': '#8a9fd6'},
            {'name': 'Community Voice', 'description': 'Shared a kindness story with the community.', 'icon': 'fa-comments', 'min_points': 0, 'color': '#6bbf9a'},
        ]
        for a in achievements:
            Achievement.objects.update_or_create(name=a['name'], defaults=a)
        self.stdout.write(f'  - Achievements: {Achievement.objects.count()}')

    def create_challenges(self):
        challenges = [
            {
                'title': 'Thank a teacher who helped you',
                'description': 'Write a note, send a message, or tell a teacher in person how they made a difference in your life. A little gratitude can mean the world to someone who gives so much.',
                'category': 'gratitude', 'difficulty': 'easy', 'points': 10, 'icon': 'fa-chalkboard-user', 'unlock_points': 0, 'is_featured': True,
            },
            {
                'title': 'Help a neighbour with a small task',
                'description': 'Offer to carry groceries, water plants, take out the trash, or help with any small task. Small help builds strong communities.',
                'category': 'helping', 'difficulty': 'easy', 'points': 15, 'icon': 'fa-people-carry-box', 'unlock_points': 0, 'is_featured': True,
            },
            {
                'title': 'Feed a stray animal',
                'description': 'Give food or clean water to a stray animal in your area. Be gentle and safe. A small act of care can brighten a life.',
                'category': 'kindness', 'difficulty': 'easy', 'points': 15, 'icon': 'fa-paw', 'unlock_points': 0, 'is_featured': True,
            },
            {
                'title': 'Donate books or clothes',
                'description': 'Find books, clothes, or items you no longer need and donate them to someone who can use them. Your unused items could be someone else\'s treasure.',
                'category': 'donation', 'difficulty': 'medium', 'points': 25, 'icon': 'fa-gift', 'unlock_points': 0, 'is_featured': False,
            },
            {
                'title': 'Give someone a genuine compliment',
                'description': 'Notice something good about someone and tell them sincerely. A genuine compliment can lift someone\'s mood for the whole day.',
                'category': 'gratitude', 'difficulty': 'easy', 'points': 10, 'icon': 'fa-face-smile', 'unlock_points': 0, 'is_featured': False,
            },
            {
                'title': 'Help an elderly person',
                'description': 'Offer your seat, help carry bags, read something aloud, or simply spend a few minutes listening. Your time and care matter.',
                'category': 'helping', 'difficulty': 'easy', 'points': 20, 'icon': 'fa-hand-holding-heart', 'unlock_points': 0, 'is_featured': False,
            },
            {
                'title': 'Plant a tree or care for a plant',
                'description': 'Plant a tree, a sapling, or even a small pot plant. Nurturing nature is an act of kindness to the planet and future generations.',
                'category': 'environment', 'difficulty': 'medium', 'points': 25, 'icon': 'fa-seedling', 'unlock_points': 30, 'is_featured': False,
            },
            {
                'title': 'Help someone who is struggling',
                'description': 'Notice someone who is having a hard time — with studies, work, or emotions — and offer your support. Listening is also helping.',
                'category': 'helping', 'difficulty': 'medium', 'points': 25, 'icon': 'fa-hands-holding', 'unlock_points': 30, 'is_featured': False,
            },
            {
                'title': 'Clean a public place',
                'description': 'Spend 15 minutes picking up litter in a park, street, or beach near you. Leave a place better than you found it.',
                'category': 'environment', 'difficulty': 'medium', 'points': 30, 'icon': 'fa-broom', 'unlock_points': 50, 'is_featured': False,
            },
            {
                'title': 'Spend quality time with family',
                'description': 'Put away distractions and spend meaningful time with a family member. Share a meal, a walk, or a real conversation.',
                'category': 'family', 'difficulty': 'easy', 'points': 15, 'icon': 'fa-people-roof', 'unlock_points': 0, 'is_featured': False,
            },
            {
                'title': 'Leave a kind note for someone',
                'description': 'Write an encouraging note and leave it where someone will find it — on a desk, a mirror, or in a lunchbox.',
                'category': 'kindness', 'difficulty': 'easy', 'points': 10, 'icon': 'fa-note-sticky', 'unlock_points': 0, 'is_featured': False,
            },
            {
                'title': 'Support a local small business',
                'description': 'Buy from a local vendor or small business and leave a kind word of appreciation. Your support helps real people.',
                'category': 'community', 'difficulty': 'easy', 'points': 15, 'icon': 'fa-store', 'unlock_points': 0, 'is_featured': False,
            },
            {
                'title': 'Share a skill with someone',
                'description': 'Teach someone something you know — a recipe, a word, a tech tip, or a life skill. Sharing knowledge is a beautiful kindness.',
                'category': 'community', 'difficulty': 'medium', 'points': 30, 'icon': 'fa-lightbulb', 'unlock_points': 100, 'is_featured': False,
            },
            {
                'title': 'Organize a small community kindness act',
                'description': 'Bring a few people together to do something kind — a clean-up, a donation drive, or helping someone in need.',
                'category': 'community', 'difficulty': 'hard', 'points': 50, 'icon': 'fa-handshake-angle', 'unlock_points': 200, 'is_featured': False,
            },
            {
                'title': 'Mentor or encourage a younger person',
                'description': 'Spend time encouraging someone younger — a student, sibling, or junior. Your words can shape their confidence.',
                'category': 'helping', 'difficulty': 'hard', 'points': 40, 'icon': 'fa-user-graduate', 'unlock_points': 150, 'is_featured': False,
            },
        ]
        for c in challenges:
            Challenge.objects.update_or_create(title=c['title'], defaults=c)
        self.stdout.write(f'  - Challenges: {Challenge.objects.count()}')

    def create_demo_content(self):
        """Create a demo user with sample activities/posts for the map and community."""
        demo_user, created = User.objects.get_or_create(
            username='kindness_demo',
            defaults={
                'email': 'demo@kindnesskarma.local',
                'first_name': 'Kindness',
                'last_name': 'Demo',
            }
        )
        if created:
            demo_user.set_unusable_password()
            demo_user.save()
            profile = demo_user.profile
            profile.full_name = 'Kindness Demo'
            profile.bio = 'Spreading kindness around the world, one act at a time.'
            profile.city = 'Global'
            profile.country = 'Earth'
            profile.save()
            self.stdout.write('  - Demo user created')
        else:
            self.stdout.write('  - Demo user already exists')

        # Sample public activities for the world map
        sample_activities = [
            {'title': 'Donated books to a local library', 'description': 'Collected 20 old books and donated them to the community library so others could enjoy them.', 'category': 'donation', 'location_name': 'Chennai, India', 'latitude': 13.0827, 'longitude': 80.2707},
            {'title': 'Planted trees in the neighbourhood', 'description': 'Planted five saplings with friends in our local park.', 'category': 'environment', 'location_name': 'Bengaluru, India', 'latitude': 12.9716, 'longitude': 77.5946},
            {'title': 'Helped an elderly neighbour', 'description': 'Carried groceries for an elderly neighbour and spent some time chatting with them.', 'category': 'helping', 'location_name': 'London, UK', 'latitude': 51.5074, 'longitude': -0.1278},
            {'title': 'Left encouraging notes at a cafe', 'description': 'Wrote small kind notes and left them on tables for strangers to find.', 'category': 'kindness', 'location_name': 'Paris, France', 'latitude': 48.8566, 'longitude': 2.3522},
            {'title': 'Volunteered at a community kitchen', 'description': 'Helped serve meals at a local community kitchen over the weekend.', 'category': 'community', 'location_name': 'New York, USA', 'latitude': 40.7128, 'longitude': -74.0060},
            {'title': 'Thanked a mentor', 'description': 'Sent a heartfelt thank-you message to a mentor who guided me through a tough time.', 'category': 'gratitude', 'location_name': 'Toronto, Canada', 'latitude': 43.6532, 'longitude': -79.3832},
            {'title': 'Beach clean-up with friends', 'description': 'Spent the morning cleaning up plastic waste from the beach.', 'category': 'environment', 'location_name': 'Sydney, Australia', 'latitude': -33.8688, 'longitude': 151.2093},
            {'title': 'Donated clothes to a shelter', 'description': 'Gathered gently used clothes and donated them to a local shelter.', 'category': 'donation', 'location_name': 'Nairobi, Kenya', 'latitude': -1.2921, 'longitude': 36.8219},
            {'title': 'Cooked a meal for family', 'description': 'Made a special dinner for my family and spent quality time together.', 'category': 'family', 'location_name': 'Tokyo, Japan', 'latitude': 35.6762, 'longitude': 139.6503},
            {'title': 'Fed stray dogs in the park', 'description': 'Brought food and water for stray dogs near the park.', 'category': 'kindness', 'location_name': 'São Paulo, Brazil', 'latitude': -23.5505, 'longitude': -46.6333},
            {'title': 'Tutored a younger student', 'description': 'Helped a younger student understand math concepts after school.', 'category': 'helping', 'location_name': 'Dubai, UAE', 'latitude': 25.2048, 'longitude': 55.2708},
            {'title': 'Shared umbrellas on a rainy day', 'description': 'Shared my umbrella with strangers at the bus stop during heavy rain.', 'category': 'kindness', 'location_name': 'Singapore', 'latitude': 1.3521, 'longitude': 103.8198},
        ]

        today = timezone.localdate()
        for i, a in enumerate(sample_activities):
            KindnessActivity.objects.get_or_create(
                user=demo_user,
                title=a['title'],
                defaults={
                    'description': a['description'],
                    'category': a['category'],
                    'activity_date': today - timedelta(days=i * 3 + 1),
                    'location_name': a['location_name'],
                    'latitude': a['latitude'],
                    'longitude': a['longitude'],
                    'is_public': True,
                }
            )

        # Sample community posts
        sample_posts = [
            {'title': 'A small thank you went a long way', 'story': 'I thanked the security guard at my building today and he told me it made his whole week. It reminded me that kindness costs nothing but means everything.', 'category': 'gratitude', 'location_name': 'Mumbai, India'},
            {'title': 'We cleaned our street together', 'story': 'A few neighbours and I spent Sunday morning picking up litter. It was fun, and the street looks so much better now!', 'category': 'environment', 'location_name': 'Cape Town, South Africa'},
            {'title': 'Books found a new home', 'story': 'I donated a box of books I had finished reading. Knowing someone else will enjoy them makes me so happy.', 'category': 'donation', 'location_name': 'Berlin, Germany'},
        ]
        for p in sample_posts:
            CommunityPost.objects.get_or_create(
                user=demo_user,
                title=p['title'],
                defaults={
                    'story': p['story'],
                    'category': p['category'],
                    'location_name': p['location_name'],
                }
            )

        self.stdout.write(f'  - Sample activities: {KindnessActivity.objects.filter(user=demo_user).count()}')
        self.stdout.write(f'  - Sample posts: {CommunityPost.objects.filter(user=demo_user).count()}')
