from django.shortcuts import render
from .models import Actividad

def lista_actividades(request):
    # Obtener todas las actividades de la base de datos
    actividades = Actividad.objects.all()
    # Enviarlas al archivo HTML
    return render(request, 'lista_actividades.html', {'actividades': actividades})
