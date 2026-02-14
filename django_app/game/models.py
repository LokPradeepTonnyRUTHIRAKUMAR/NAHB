from django.db import models
from django.contrib.auth.models import User

class Play(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    story_id = models.IntegerField()
    ending_page_id = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
