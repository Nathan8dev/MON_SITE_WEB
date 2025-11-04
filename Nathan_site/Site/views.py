from django.shortcuts import render

def Accueil(request):
    return render(request, 'base.html')

def Details(request):
    return render(request,'Site/details.html')
