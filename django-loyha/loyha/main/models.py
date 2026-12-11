from django.contrib.auth.models import AbstractUser
from django.db import models




class Question(models.Model):
    question = models.CharField(max_length=100)

    def __str__(self):
        return self.question


class Choice(models.Model):
    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name="choices",
    )
    choice_text = models.CharField(max_length=100)
    scores = models.IntegerField(default=0)

    def __str__(self):
        return self.choice_text
    
    
