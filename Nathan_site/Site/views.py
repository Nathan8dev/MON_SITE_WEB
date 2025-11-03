from django.shortcuts import render

def Accueil(request):
    return render(request, 'Site/Index.html')
