from django.db import models
from django.core.validators import RegexValidator


class student(models.Model):
    name = models.CharField(max_length=50)
    age = models.IntegerField()
    address = models.CharField(max_length=100)
    std = models.IntegerField()

# Create your models here.
class login(models.Model):
    email=models.EmailField(max_length=100)
    password=models.CharField(max_length=100)
    keyuser=models.CharField(max_length=20)

class registration(models.Model):
   
    name=models.CharField(max_length=100)
    #phone=models.CharField(max_length=100)
    phone = models.CharField(max_length=100, validators=[RegexValidator(r'^\+?1?\d{9,15}$')])
    #email=models.EmailField(max_length=100)
    email = models.EmailField(max_length=100, unique=True)
    password=models.CharField(max_length=100)
def __str__(self):
        return self.name

class teacher(models.Model):

    name=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    email=models.EmailField(max_length=100)
    password=models.CharField(max_length=100)
    status=models.CharField(max_length=50,default="Pending")
def __str__(self):
        return self.name

class course(models.Model):
    name=models.CharField(max_length=100)
    price=models.IntegerField()
    courseimage=models.ImageField(upload_to='courseimage/')


class category(models.Model):

    name=models.CharField(max_length=100)
    catimage=models.ImageField(upload_to='catimage/')

    def __str__(self):
        return self.name

class video_upload(models.Model):

    title=models.CharField(max_length=100)
    description=models.CharField(max_length=1000)
    thumbnail=models.ImageField(upload_to='thumbnail/')
    videofile=models.FileField(upload_to='video/')

class feedbacks(models.Model):
    std_id=models.ForeignKey("registration",on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    email=models.EmailField(max_length=100)
    feedbacks=models.CharField(max_length=100)
    

class livesession(models.Model):
    teacherid=models.ForeignKey("teacher",on_delete=models.CASCADE)
    title=models.CharField(max_length=100)
    time=models.TimeField()
    link=models.CharField(max_length=200)