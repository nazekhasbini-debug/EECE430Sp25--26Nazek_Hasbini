from django.db import models

class Player(models.Model):
    name = models.CharField(max_length=100)
    dateJoined = models.DateField()
    position = models.CharField(max_length=50)
    salary = models.FloatField()
    contactPerson = models.CharField(max_length=100)

    def __str__(self):
        return self.name