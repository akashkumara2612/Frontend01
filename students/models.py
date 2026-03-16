from django.db import models

class Students(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField()
    contact = models.CharField(max_length=15)

    class Meta:
        db_table = "Students"