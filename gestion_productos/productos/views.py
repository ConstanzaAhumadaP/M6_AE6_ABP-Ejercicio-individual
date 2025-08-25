from django.shortcuts import render
from django.http import HttpResponse

def inicio(request):
    return HttpResponse("¡Hola! Esta es la página de inicio de Gestión de Productos.")
