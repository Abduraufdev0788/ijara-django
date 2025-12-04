from django.db import models

class User(models.Model):
    first_name = models.CharField(max_length=128)
    last_name = models.CharField(max_length=128)
    phone = models.CharField(max_length=13)
    email = models.EmailField()
    password = models.CharField(max_length=256)
    

    def __str__(self):
        return self.first_name

