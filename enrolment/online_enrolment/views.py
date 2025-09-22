from django.shortcuts import render
from .models import Account,Mothers_details,Fathers_detail,Guardian_detail,Adviser_detail,Sub_Teacher_detail



# def show_accounts(request):
#     accounts = Account.objects.all()
#     return render(request, 'accounts.html', {'accounts': accounts})

def base(request):
    mothers = Mothers_details.objects.all()
    fathers = Fathers_detail.objects.all()
    guardians = Guardian_detail.objects.all()
    advisers = Adviser_detail.objects.all()
    sub_teachers = Sub_Teacher_detail.objects.all()


    return render(request, 'base.html', {'mothers': mothers,'fathers': fathers,'guardians': guardians,'advisers': advisers,'sub_teachers': sub_teachers})
















def show_mothers(request):
    mothers = Mothers_details.objects.all()
    return render(request, 'mothers.html', {'mothers': mothers})

def show_fathers(request):
    fathers = Fathers_detail.objects.all()
    return render(request, 'fathers.html', {'fathers': fathers})

def show_guardians(request):
    guardians = Guardian_detail.objects.all()
    return render(request, 'guardians.html', {'guardians': guardians})

def show_advisers(request):
    advisers = Adviser_detail.objects.all()
    return render(request, 'advisers.html', {'advisers': advisers})

def show_sub_teachers(request):
    sub_teachers = Sub_Teacher_detail.objects.all()
    return render(request, 'sub_teachers.html', {'sub_teachers': sub_teachers})
