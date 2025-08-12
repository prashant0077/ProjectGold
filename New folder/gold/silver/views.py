# from django.http import HttpResponse

# def home(request):
#     return HttpResponse("diamond is the hardest element in the world")


from django.shortcuts import render ,redirect
from .forms import ContactForm, ProjectForm

from .models import Login
from .models import Contact
from .models import Project

def home(request):
    login = Login.objects.all()
    return render(request, 'copper.html',{"login":login})


def about(request):
    return render(request, 'About.html')


def contact(request):   
    contact = Contact.objects.all()
    return render(request,'Contact.html', {'contact':contact})


def project(request):
    project = Project.objects.all()
    return render(request,'Project.html',{'project':project})

def foot(request):  
    return render (request, 'foot.html')

def Contact_form(request):
     form = ContactForm(request.POST)

     return render(request, 'contact_form.html', {'form':form})



def Project_form(request):
    if request.method=="POST":
        form = ProjectForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('sucess')
    else:
        form = ProjectForm()
    
    return render(request, 'Project_form.html',{'form':form})


def Contact_form(request):
    if request.method=="POST":
        form = ContactForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('sucess')
    else:
        form = ContactForm()
    
    return render(request, 'contact_form.html',{'form':form})


    #  form = ProjectForm(request.POST)
    #  return render(request,'Project_form.html',{'form':form} )

def sucess(request):
    return render(request, 'sucess.html')