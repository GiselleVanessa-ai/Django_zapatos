from django.shortcuts import render

# Create your views here.

from .models import Zapato

def lista_zapatos(request):
    zapatos = Zapato.objects.all()
    return render(request, "lista.html", {"zapatos": zapatos})
