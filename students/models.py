from django.db import models
from django.contrib.auth.models import User

class ExamForm(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100)
    course = models.CharField(max_length=50)
    year = models.IntegerField()
    address = models.TextField()
    phone = models.CharField(max_length=15)

    def __str__(self):
        return self.full_name
