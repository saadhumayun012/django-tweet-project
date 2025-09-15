from django import forms
from .models import Tweet

class TweetForm(forms.ModelForm):
    class Meta:
        model =  Tweet
        fields = ['tweet_text', 'tweet_photo'] #Field names are defined when creating the model in models.py