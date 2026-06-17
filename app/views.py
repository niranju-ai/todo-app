from django.shortcuts import render,redirect
from .models import table1
# Create your views here.
def index(request):
    item=table1.objects.all()
    if request.method=='POST':
        a=request.POST.get('task-name')
        b=request.POST.get('task-date')
        table1.objects.create(taskname=a,taskdate=b)
        return redirect('home')
    return render(request,'app.html', {'item': item})

def deletetask(request,id):
    a=table1.objects.filter(id=id)
    a.delete()
    return redirect('home')

def update(request,id):
    a=table1.objects.get(id=id)
    if request.method=='POST':
        a.taskname=request.POST.get('task-name')
        a.taskdate=request.POST.get('task-date')
        a.save()
        return redirect('home')
    return render(request,'update.html',{'a':a})
