from django.db import models

# Create your models here.
class Topic(models.Model):
    name=models.TextField(max_length=200)

    def __str__(self):
        return self.name
    
class Entry(models.Model):
    topic=models.ForeignKey(Topic,on_delete=models.CASCADE)
    name= models.TextField(max_length=500)
    data= models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
