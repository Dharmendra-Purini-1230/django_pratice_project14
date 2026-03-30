from django.db import models

# Create your models here.
class Dept(models.Model):
    deptno = models.IntegerField(primary_key=True)
    dname = models.CharField(max_length=50,unique=True)
    loc = models.CharField(max_length=50)
    
class Emp(models.Model):
    empno = models.IntegerField(primary_key=True)
    ename = models.CharField()
    job = models.CharField()
    mgr = models.ForeignKey('self',null=True,blank=True,on_delete=models.SET_NULL)
    hiredate = models.DateField()
    sal = models.DecimalField(max_digits=10,decimal_places=2)
    comm = models.DecimalField(null=True,blank=True,max_digits=8,decimal_places=2)
    deptno = models.ForeignKey(Dept,on_delete=models.CASCADE)

class Salgrade(models.Model):
    grade = models.CharField()
    lowsal = models.DecimalField(max_digits=10,decimal_places=2)
    highsal = models.DecimalField(max_digits=10,decimal_places=2)