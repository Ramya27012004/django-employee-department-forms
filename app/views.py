from django.shortcuts import render
from app.forms import *
from app.models import *
from django.http import HttpResponse
# Create your views here.
def insert_deptform(request):
    EQDDJFO=Deptform()
    d={'EQDDJFO':EQDDJFO}
    if request.method=='POST':
        EQDDJFO=Deptform(request.POST)
        if EQDDJFO.is_valid():
            # deptno=EQDDJFO.cleaned_data['deptno']
            # dname=EQDDJFO.cleaned_data['dname'] 
            # loc=EQDDJFO.cleaned_data['loc']
            # TDO=Dept.objects.get_or_create(deptno=deptno,dname=dname,loc=loc)
            # if TDO[1]:
            return HttpResponse(str(EQDDJFO.cleaned_data))
        else:
            return HttpResponse('Data Already Exists')

    return render(request,'insert_deptform.html',d)
def insert_empform(request):
    EQEDJFO=Empform()
    d={'EQEDJFO':EQEDJFO}
    if request.method=='POST':
        EQEDJFO=Empform(request.POST)
        if EQEDJFO.is_valid():
            # empno=EQEDJFO.cleaned_data['empno']
            # ename=EQEDJFO.cleaned_data['ename'] 
            # job=EQEDJFO.cleaned_data['job']
            # mgr=EQEDJFO.cleaned_data['mgr']
            # if mgr:
            #     try:
            #         mgr_obj = Emp.objects.get(empno=mgr)
            #     except Emp.DoesNotExist:
            #         mgr = None
            # else:
            #     mgr= None
            # hiredate=EQEDJFO.cleaned_data['hiredate']
            # sal=EQEDJFO.cleaned_data['sal']
            # comm=EQEDJFO.cleaned_data['comm']
            # deptno=EQEDJFO.cleaned_data['deptno']
            # try:
            #     deptno = Dept.objects.get(deptno=deptno)
            # except Dept.DoesNotExist:
            #     deptno = None

            # TEO=Emp.objects.get_or_create(empno=empno,ename=ename,job=job,mgr=mgr,hiredate=hiredate,sal=sal,comm=comm,deptno=deptno)
            # if TEO[1]:
            return HttpResponse(str(EQEDJFO.cleaned_data))
        else:
            return HttpResponse('Data Already Exists')
    return render(request,'insert_empform.html',d)
