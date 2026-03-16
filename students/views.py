from django.shortcuts import redirect, render

from students.forms import studentsForm
from students.models import Students


def index(request):
    studentss = Students.objects.all()
    return render(request, 'index.html', {'studentss': studentss})


def destroy(request, id):
    student = Students.objects.get(id=id)
    student.delete()
    return redirect('/')


def edit(request, id):
    student = Students.objects.get(id=id)
    return render(request,'edit.html', {'students':student})


def update(request, id):
    student = Students.objects.get(id=id)

    form = studentsForm(request.POST, instance=student)

    if form.is_valid():
        form.save()
        return redirect("/")

    return render(request, 'edit.html', {'students': student})


def addnew(request):
    form = studentsForm()

    if request.method == 'POST':
        form = studentsForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('/')

    return render(request, 'addnew.html', {'form': form})