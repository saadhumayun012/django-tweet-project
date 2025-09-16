from django.db import models
from django.contrib.auth.models import User

class Tweet(models.Model):
    tweet_user = models.ForeignKey(User, on_delete=models.CASCADE)
    tweet_text = models.TextField(max_length=300)
    tweet_photo = models.ImageField(upload_to='photos/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.tweet_user.username} - {self.tweet_text[:20]}..."
