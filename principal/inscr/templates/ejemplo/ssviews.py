from django.shortcuts import render
from .forms import ContactoForm
from .models import bdestudiant
from .forms import ProfesorForm


# Create your views here.
def inscview(request):
    return render(request, 'inscr.html')
#════════════════════════════════════════
def ins2view(request):
    return render(request, 'alumn.html')
#════════════════════════════════════════
def EstViewCons(request):
    estudi = bdestudiant.objects.all()
    data = {
        'estudiantes':estudi
    }
    return render(request, 'consestu.html', data )  
#-----------------------------------------------
def EstudianteView(request):
    data = {
        'form': ContactoForm()
    }
    if request.method == "POST":
       formulario=ContactoForm(data=request.POST)
       
       if formulario.is_valid():
          formulario.save()
          data["mensaje"]="Contacto Guardado"
       else:
          data["form"]="formulario"
              
       return render(request, 'estudiante.html', data)
#════════════════════════════════════════
def ProfesorView(request):
    data = {
        'form': ProfesorForm()
    }
    
    if request.method == "POST":
       formulari2=ProfesorForm(data=request.POST)
       
       if formulari2.is_valid():
          formulari2.save()
          data["mensaje"]="Profesor Guardado"
       else:
          data["form"]="formulario"
              
       return render(request, 'profesor.html', data)
#------------------------------------------------
def Naveg3View(request):
    return render(request, 'naveg3.html')
#---------------------------------------