from django.db import models

class student_details(models.Model):
    Name=models.CharField(max_length=30,null=True)
    Mobile=models.IntegerField(null=True)
    Email=models.EmailField(max_length=30,null=True)
    Password=models.CharField(max_length=30,null=True)
    
    def __str__(self):
        return self.Name
