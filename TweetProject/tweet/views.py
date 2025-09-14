from django.shortcuts import render

# Create your views here.
def tweet_home(request):
    return render(request, 'index.html')