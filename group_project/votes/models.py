from django.db import models

class Vote(models.Model):
    title = models.CharField(max_length=200)


class VoteOption(models.Model):
    vote = models.ForeignKey(Vote, on_delete=models.CASCADE)
    text = models.CharField(max_length=100)
    count = models.PositiveIntegerField(default=0)
