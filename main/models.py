from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Brand(models.Model):
    name = models.CharField(max_length=150)
    image = models.ImageField(upload_to=True, null=True, blank=True)

    def __str__(self):
        return self.name


class Car(models.Model):
    name = models.CharField(max_length=250)
    price = models.IntegerField()
    image = models.ImageField(upload_to=True, null=True, blank=True)
    year = models.IntegerField(validators=[MinValueValidator(1900), MaxValueValidator(2026)])
    speed = models.IntegerField()
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)

    def __str__(self):
        return self.name
