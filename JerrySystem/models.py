from django.contrib.auth.models import AbstractBaseUser, BaseUserManager
from django.db import models

class MyUserManager(BaseUserManager):
    def create_user(self, username, password=None, is_superuser=False, **extra_fields):
        if not username:
            raise ValueError('The Username field must be set')
        user = self.model(username=username, **extra_fields)
        user.set_password(password)
        user.is_superuser = is_superuser
        user.save(using=self._db)
        return user

    def create_superuser(self, username, password=None, **extra_fields):
        return self.create_user(username, password, is_superuser=True, **extra_fields)

class User(AbstractBaseUser):
    id_user = models.AutoField(primary_key=True)
    username = models.CharField(max_length=50, unique=True)
    is_superuser = models.BooleanField(default=False)
    password = models.CharField(max_length=128)

    objects = MyUserManager()

    USERNAME_FIELD = 'username'


def user_to_json(user):
    return {
        'id': user.id,
        'username': user.username,
        'is_superuser': user.is_superuser,
    }
