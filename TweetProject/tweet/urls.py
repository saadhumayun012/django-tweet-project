from django.urls import path
from . import views

urlpatterns = [
    path('', views.tweet_home, name='tweet_home'),
    path('tweet-create/', views.tweet_create, name="tweet_create")
]