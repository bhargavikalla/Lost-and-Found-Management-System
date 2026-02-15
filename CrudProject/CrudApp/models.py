from django.db import models

class Item(models.Model):
    STATUS_CHOICES = [("Lost", "Lost"), ("Found", "Found")]

    title = models.CharField(max_length=100)
    description = models.TextField()
    location = models.CharField(max_length=100)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, null=True)
    date = models.DateField()
    image = models.ImageField(upload_to="profiles/", blank=True, null=True)
    contact_info = models.CharField(max_length=100)
    resolved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)




class Profile(models.Model):
    name=models.CharField(max_length=30)
    image=models.ImageField(upload_to="profiles/")




    

