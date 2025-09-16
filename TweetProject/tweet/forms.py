from django import forms
from .models import Tweet
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class TweetForm(forms.ModelForm):
    class Meta: #standard practice
        model =  Tweet
        fields = ['tweet_text', 'tweet_photo'] #Field names are defined when creating the model in models.py

class UserRegisterForm(UserCreationForm):
    email = forms.EmailField()
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2') #we are usig tupple in this case for built in forms in django