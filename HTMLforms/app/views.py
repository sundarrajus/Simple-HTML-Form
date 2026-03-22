from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def htmlforms(request):
    if request.method=='POST':
        un=request.POST['us']
        ps=request.POST['ps']
        return HttpResponse(f"your login details is {un} {ps} ")

    return render(request,'htmlforms.html')