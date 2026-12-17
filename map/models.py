from django.db import models


class Country(models.Model):
    name = models.CharField(max_length=150, unique=True)

    def __str__(self):
        return self.name


class City(models.Model):
    city = models.CharField(max_length=150, db_index=True)
    country = models.ForeignKey(Country, on_delete=models.CASCADE, related_name="cities", null=True, blank=True,)

    def __str__(self):
        return self.city


class Sight(models.Model):
    name = models.CharField(max_length=150)
    location = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    age = models.IntegerField()
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name="sights", null=True, blank=True,)

    def __str__(self):
        return self.name