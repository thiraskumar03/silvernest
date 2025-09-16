from django.db import models

class OldAgeHome(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    address = models.TextField()
    contact = models.CharField(max_length=10)
    password = models.CharField(max_length=128)  # Store hashed passwords ideally

    class Meta:
        db_table = 'oldage_home'

class SilvernestDonor(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=254, unique=True)
    contact = models.CharField(max_length=15)
    password = models.CharField(max_length=100)

    class Meta:
        db_table = 'silvernest_donors'


    