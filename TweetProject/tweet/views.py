from django.shortcuts import render
from .models import Tweet
# Create your views here.
def tweet_home(request):
    tweets = Tweet.objects.all()
    return render(request, 'tweet_home.html', {"tweets": tweets})