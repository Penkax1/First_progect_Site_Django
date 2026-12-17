from django.db import models

class User(models.Model):
    username = models.CharField("Имя пользователя",max_length=200)
    password = models.CharField("Пароль", max_length=80)
    data_register = models.DateField(auto_now=True, blank=True)
    