from django.db import models


class Vote(models.Model):

    voter_id = models.CharField(max_length=100)
    candidate = models.CharField(max_length=100)

    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.voter_id} voted for {self.candidate}"