from django.shortcuts import render
from .models import Projet

def Accueil(request):
    projets = Projet.objects.all().order_by('-date_creation')
    context = {
        'projets': projets
    }
    return render(request, 'Site/Index.html', context)

def Details(request):
    return render(request,'Site/details.html')

