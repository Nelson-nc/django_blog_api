from django.db import models
from django.conf import settings


class Post(models.Model):
    title = models.CharField("post title", max_length=100)
    body = models.TextField("post content")
    created_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)
    author_id = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="post")

    def __str__(self) -> str:
        return self.title


class Comment(models.Model):
    post_id = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comment")
    body = models.TextField("comment content")
    created_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)
    author_id = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="comment")

    def __str__(self) -> str:
        return f"Comment for(Author: {self.author_id}, Post: {self.post_id})"