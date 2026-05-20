from django.db import models

class Customer(models.Model):
    name = models.CharField(max_length=100)      # customer name
    email = models.EmailField()                  # customer email
    phone = models.CharField(max_length=20)      # customer phone number
    address = models.TextField()                 # customer address

    def __str__(self):
        return self.name                         # show the customer name clearly
