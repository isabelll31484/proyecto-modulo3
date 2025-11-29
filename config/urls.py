from django.contrib import admin
from django.urls import path
from actividades.views import lista_actividades  # Importamos la vista

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', lista_actividades, name='home'), # La ruta vacía '' es la página principal
]
