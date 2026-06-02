from django.db import models
from django.contrib.auth.models import AbstractUser
from .managers import CustomUserManager


class User(AbstractUser):
    username = models.CharField(max_length=50)
    email = models.EmailField("Email address", unique=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    objects = CustomUserManager() # type: ignore

    def __str__(self) -> str:
        return f"Username: {self.username}, Email: {self.email}"