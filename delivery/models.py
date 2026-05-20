from django.db import models


class Delivery(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField()
    customer_number = models.CharField(max_length=50)
    phone = models.CharField(max_length=20)

    def __str__(self):
        return self.name
