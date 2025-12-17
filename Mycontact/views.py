from django.forms import ModelForm
from django.http import HttpResponse
from django.shortcuts import render

from Mycontact.forms import contactform2
from .models import Contact
# Create your views here.
def controleform(request):
    if request.method=='POST':
        firstname=request.POST['firstname']      
        lastname=request.POST['lastname']
        email=request.POST['email']
        message=request.POST['message']
        
        
        contact = Contact.objects.create(firstname=firstname,lastname=lastname,email=email,message=message)

        return HttpResponse('<h2>Data has been submitted</h2>')

    return render(request,'myform1.html')
def controleform2(request):
    if request.method=='POST':
        form = contactform2(request.POST)
        if form.is_valid():
            f=form.cleaned_data['firstname']      
            l=form.cleaned_data['lastname']
            e=form.cleaned_data['email']
            m=form.cleaned_data['message']
        
        contact = Contact.objects.create(firstname=f,lastname=l,email=e,message=m)


        return HttpResponse('<h2>Data has been submitted</h2>')
    else:
         form = contactform2()
    return render(request,'myform2.html',{'mycontactform2':form})
class contactform3(ModelForm):
    class Meta:
        model = Contact
        fields = '__all__'
def controleform3(request):
    if request.method=='POST':
        form = contactform3(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse('<h2>Data has been submitted</h2>')
    else:
         form = contactform3()
    return render(request,'myform3.html',{'mycontactform3':form})