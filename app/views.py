from django.shortcuts import render
from app.models import *
from django.http import HttpResponse

# Create your views here.
def insert_emp(request):
    dept_no = int(input('enter deptno:'))
    list_do = Dept.objects.filter(deptno = dept_no)
    if list_do:
        do = list_do[0]
        empno = int(input('enter empno:'))
        ename = input('enter ename:')
        sal = int(input('enter the salaray:'))
        job = input('enter desgination:')
        hiredate = input('enter the hire datr inthe form of yyy-mm-dd:')
        comm = input('enter commission:')
        if comm:
            comm = int(comm)
        else:
            comm = None
        mgr = input('enter mgr:')
        if mgr:
            lmo = Emp.objects.filter(empno = int(mgr))
            if lmo:
                mgr = lmo[0]
            else:
                mgr = None
        else:
            mgr = None
        teo = Emp.objects.get_or_create(empno = empno,ename = ename,job = job,hiredate = hiredate,mgr = mgr,sal = sal,comm = comm,deptno = do)
        if teo:
            return HttpResponse(f'{empno} is crated sucessfully')
    else:
        return HttpResponse('department no not present')
