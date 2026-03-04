from django.shortcuts import render, redirect
from django.views.generic.list import ListView 
from .models import cursomodel

# Create your views here.


class CursoList(ListView):
    model = cursomodel
    template_name = 'curso.html'

    def get_queryset(self):
        return cursomodel.objects.filter(estatu=True)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context ['titulo'] = 'Elimina curso'
        return context

def elimina_curso(request, id):
   cursomodel = cursomodel.objects.get(id = id)
   cursomodel.delete()

   return redirect('/')
