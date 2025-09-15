from django.shortcuts import render, redirect
from .models import Tweet
from .forms import TweetForm
# Create your views here.
def tweet_home(request):
    tweets = Tweet.objects.all()
    return render(request, 'tweet_home.html', {"tweets": tweets})

def tweet_create(request):
    if request.method == 'POST':
        form = TweetForm(request.POST, request.FILES)
        if form.is_valid():
            tweet = form.save(commit=False)
            tweet.tweet_user = request.user
            tweet.save()
            return redirect('tweet_home')  
    else:
        form = TweetForm()
    return render(request, 'tweet_create.html', {"form": form})