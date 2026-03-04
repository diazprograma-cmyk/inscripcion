# Vista Basadas en Funciones
# importar listview para la vista basada en Clase

from django.shortcuts import render,redirect
from django.http import httpResponse

def producto(request):
    prod = bdproucto.objects.all()
    data = 'prod':bdproducto

    return render(request, 'producto.html', data)


    
# Vista Basadas en Clase
# importar listview para la vista basada en Clase

from django.views.generic import listview 

class producto(listview):
    model = bdproducto
    template_name = 'producto.html'    