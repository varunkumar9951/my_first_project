from django.shortcuts import render,redirect
from app1.forms import StudentForm
from django.contrib import messages
from app1.models import StudentTable

# Create your views here.
def Std_View(request):
    if request.method=='POST':
        form=StudentForm(request.POST)
        if form.is_valid():
            s=StudentTable(
                Sid=form.cleaned_data['Sid'],
                name=form.cleaned_data['name'],
                email=form.cleaned_data['email'],
                marks=form.cleaned_data['marks'],
                phonenumber=form.cleaned_data['phonenumber'])
            s.save()
            messages.success(request,'Sucessfully Submitted.....!')
            return redirect('std_view')
    else:
        form=StudentForm()
    return render(request,'std_form.html',{'form':form})

