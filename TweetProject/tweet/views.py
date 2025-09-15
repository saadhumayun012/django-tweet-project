from django.shortcuts import render, redirect, get_object_or_404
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
    return render(request, 'tweet_form.html', {"form": form})

def tweet_edit(request, tweet_id):
    tweet = get_object_or_404(Tweet, pk=tweet_id, tweet_user=request.user)
    if request.method == 'POST':
        form = TweetForm(request.POST, request.FILES, instance = tweet)
        if form.is_valid():
            tweet = form.save(commit=False)
            tweet.tweet_user = request.user
            tweet.save()
            return redirect("tweet_home")
    else:
        form = TweetForm(instance=tweet)
    return render(request, 'tweet_form.html', {"form": form}) 

def tweet_delete(request, tweet_id):
    tweet = get_object_or_404(Tweet, pk=tweet_id, tweet_user=request.user)
    if request.method == 'POST':
        tweet.delete()
        return redirect("tweet_home")
    return render(request, 'tweet_delete.html')
