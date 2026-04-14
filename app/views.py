from django.shortcuts import render
from app.models import *
from django.http import HttpResponse
from django.db.models import F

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



def empdeptjoin(request):
   # qslemp = Emp.objects.select_related('deptno').all()
   qslemp = Emp.objects.all()
   qslemp = Emp.objects.select_related('deptno').filter(sal__gt = 3000)
   qslemp = Emp.objects.select_related('deptno').filter(deptno__dname = 'accounting')
   d = {'qslemp':qslemp}
   return render(request,'empdeptjoin.html',d)


def empself(request):
    qslemp = Emp.objects.all()
    #qslemp = Emp.objects.filter(ename = 'ford')
    #qslemp = Emp.objects.select_related('mgr').filter(mgr__sal__gt = 1500)
    d = {'qslemp':qslemp}
    return render(request,'empself.html',d)

def emp_dept_mgr(request):
    qslemp = Emp.objects.all()
    qslemp = Emp.objects.select_related('deptno','mgr').all()
    qslemp = Emp.objects.select_related('deptno','mgr').filter(deptno__loc= 'dallas')
    qslemp = Emp.objects.select_related('deptno','mgr').filter(mgr__isnull = True)
    
    d = {'qslemp':qslemp}
    return render(request,'emp_dept_mgr.html',d)


def depttoemp(request):
    deptemp = Dept.objects.all()
    deptemp = Dept.objects.prefetch_related('emp_set').all
    d = {'deptemp':deptemp}
    return render(request,'depttoemp.html',d)


def emp_f_clause(request):
    empo = Emp.objects.filter(sal__gt = F('mgr__sal'))
    empo = Emp.objects.filter( comm__isnull= False,sal__gt = F('comm'))
    
    d = {'empo':empo}
    return render(request,'emp_f_clause.html',d)