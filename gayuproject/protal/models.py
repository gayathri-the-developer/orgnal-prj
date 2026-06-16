from django.db import models

# Create your models here.
from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    college = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Internship(models.Model):
    company_name = models.CharField(max_length=100)
    title = models.CharField(max_length=100)
    duration = models.CharField(max_length=50)
    stipend = models.CharField(max_length=50)

    def __str__(self):
        return self.title