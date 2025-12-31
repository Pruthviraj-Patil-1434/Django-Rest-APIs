from django.db import models

# Create your models here.
class Company(models.Model):
    name=models.CharField(max_length=20)
    depts=models.IntegerField()
    location=models.CharField(max_length=50)
    about=models.TextField()
    type=models.CharField(max_length=100,choices=(('IT','IT'),
                                                    ('ME','ME'),
                                                    ('GOV','GOV')))
    date=models.DateTimeField(auto_now=True)
    active=models.BooleanField(default=True)

    def __str__(self):
        return self.name

class Employee(models.Model):
    ename=models.CharField(max_length=20)
    eage=models.IntegerField()
    dept=models.CharField(max_length=10)
    phone=models.CharField(max_length=10)
    email=models.CharField(max_length=30)
    position=models.CharField(max_length=20,choices=(('Manager','GM')
                                                     ,('Software Developer','SDE')))
    company=models.ForeignKey(Company,on_delete=models.CASCADE)