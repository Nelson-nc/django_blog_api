from django.db import models
from django.contrib.auth.models import User


class Post(models.Model):
    title = models.CharField("post title", max_length=100)
    body = models.TextField("post content")
    created_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)
    author_id = models.ForeignKey(User, on_delete=models.CASCADE, related_name="post")

    def __str__(self) -> str:
        return self.title
