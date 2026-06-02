from django.db import models

# Create your models here.
class employee(models.Model):
    name = models.TextField(max_length=100,null=False,blank=False)
    position = models.TextField(max_length=50,null=False,blank=False)
    office = models.TextField(max_length=50,null=False,blank=False)
    age = models.IntegerField(default=0,null=False,blank=False)
    start_date = models.DateField(null=False,blank=False)
    salary = models.IntegerField(null=False,blank=False)
    status= models.BooleanField(default=True)
    created=models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        db_table="employer"
        ordering =["-created"]

    def __str__(self):
        return self.name
