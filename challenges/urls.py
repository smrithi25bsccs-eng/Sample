from django.urls import path
from . import views

app_name = 'challenges'

urlpatterns = [
    path('', views.challenge_list, name='list'),
    path('my/', views.my_challenges, name='my_challenges'),
    path('<int:pk>/', views.challenge_detail, name='detail'),
]
