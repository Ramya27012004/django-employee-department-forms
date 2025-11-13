from django import forms
from app.models import *
d=[('10',10),('20',20),('30',30),('40',40)]
class Deptform(forms.Form):
    deptno=forms.IntegerField()
    dname=forms.CharField()
    loc=forms.CharField()
class Empform(forms.Form):
    empno=forms.IntegerField()
    ename=forms.CharField()
    job=forms.CharField()
    mgr=forms.IntegerField()
    hiredate=forms.DateField()
    sal=forms.DecimalField(max_digits=8,decimal_places=3)
    comm=forms.DecimalField(max_digits=8,decimal_places=4)
    deptno=forms.ChoiceField(choices=d,widget=forms.RadioSelect)