from django.db import models



class Login (models.Model):
    name = models.CharField(max_length=100)
    contact = models.IntegerField()
    email = models.EmailField(max_length=50)


    def __str__(self):
        return self.name
    
class Contact (models.Model):
    username = models.CharField(max_length=100)
    contact = models.IntegerField()
    email = models.EmailField(max_length=50)
    
    def __str__(self):
        return self.username
    

class Project (models.Model):
    Project_name = models.CharField(max_length=100)
    contact = models.IntegerField()
    date = models.DateField()

    def __str__(self):
        return self.Project_name

# Create your models here.
