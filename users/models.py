from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _
from . manager import CusetomUserManager


class CustomUser(AbstractUser):
    """A custom user"""
    username = None
    email = models.EmailField(_("email_address"), unique=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []
    objects = CusetomUserManager()

    def __str__(self):
        return self.email
