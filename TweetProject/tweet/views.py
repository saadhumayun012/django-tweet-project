from django.shortcuts import render, redirect, get_object_or_404
from .models import Tweet
from .forms import TweetForm, UserRegisterForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.db.models import Q
# Create your views here.
def tweet_home(request):
    query = request.GET.get('q')
    if query:
        tweets = Tweet.objects.filter(Q(tweet_user__username__icontains=query)).order_by('-created_at')
    else:
        tweets = Tweet.objects.all().order_by('-created_at')
    return render(request, 'tweet_home.html', {"tweets": tweets})

@login_required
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

@login_required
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
 
@login_required
def tweet_delete(request, tweet_id):
    tweet = get_object_or_404(Tweet, pk=tweet_id, tweet_user=request.user)
    if request.method == 'POST':
        tweet.delete()
        return redirect("tweet_home")
    return render(request, 'tweet_delete.html')

def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            tweet_user = form.save(commit=False)
            tweet_user.set_password(form.cleaned_data['password1'])
            tweet_user.save()
            login(request, tweet_user)
            return redirect("tweet_home")
    else:
        form = UserRegisterForm()
    return render(request, 'register.html', {"form": form})