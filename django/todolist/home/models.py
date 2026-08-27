from django.db import models

# Create your models here.
class Task(models.Model):
    title =  models.CharField(max_length=30)
    description =  models.CharField(max_length=100)
    time = models.DateTimeField(auto_now=True)
    status = models.CharField(max_length=10, default= "pending")

    def __str__(self):
        return self.title