from django.db import models

# Create your models here.

class USERDATA(models.Model):
    username = models.CharField(max_length=64)
    password = models.CharField(max_length=64)
    email = models.CharField(max_length=64)
    student_id = models.CharField(max_length=64)
    item_price = models.IntegerField()

    def __str__(self):
        return f'Username: {self.username} \n password: {self.password} \n email: {self.email} \n student ID: {self.student_id} \n item price: {self.item_price}'