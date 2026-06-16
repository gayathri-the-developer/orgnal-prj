from django.shortcuts import render, redirect

# Createfrom django.shortcuts import render, redirect
from .models import Internship
from .forms import StudentForm

def home(request):
    internships = Internship.objects.all()
    return render(request, 'home.html', {'internships': internships})


def register(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = StudentForm()

    return render(request, 'register.html', {'form': form}) 
