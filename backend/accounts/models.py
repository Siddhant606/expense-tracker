from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """
    Custom User model.

    We inherit from Django's AbstractUser so that we can
    extend it later without breaking the database.
    """

    email = models.EmailField(unique=True)

    def __str__(self):
        return self.username
