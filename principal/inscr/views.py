from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import bdestudiant, bdprofesor, bdgrupos, bdcurso, bdmateria, bdaulas, bdtandas, bdhorario, bdcalifica, bdcobros, bdinscripcio
from .forms import ContactoForm, ProfesorForm, GruposForm, CursoForm, MateriaForm, AulasForm, TandaForm, HorarioForm, CalificaForm, InscricioForm, CobrosForm

from django.views.generic.list import ListView 


def inscview(request):
    return render(request, 'inscr.html')
#---------------------------------------
def ins2view(request):
    return render(request, 'alumn.html')
#---------------------------------------

#================================================
# LISTADO    
#================================================
def EstViewCons(request):
    Estudiantes = bdestudiant.objects.all()
    data = {
         'estudiantes': Estudiantes
    }

    return render(request, 'consestu.html', data)
#------------------------------------------------
def ProfViewCons(request):
    Profesores = bdprofesor.objects.all()
    data = {
        'profesores': Profesores
    }
    return render(request, 'consprof.html', data)
#------------------------------------------------
def GrupViewCons(request):
    Grupos = bdgrupos.objects.all()
    data = {
        'grupos': Grupos
    }
    return render(request, 'consgrup.html', data)
#------------------------------------------------
def CursViewCons(request):
    Curso = bdcurso.objects.all()
    data = {
        'curso': Curso
    }
    return render(request, 'conscurs.html', data)
#------------------------------------------------
def MatViewCons(request):
    Materia = bdmateria.objects.all()
    data = {
        'materia': Materia
    }
    return render(request, 'consmate.html', data)
#------------------------------------------------
def AulaViewCons(request):
    Aula = bdaulas.objects.all()
    data = {
        'aula': Aula
    }
    return render(request, 'consaula.html', data)
#------------------------------------------------
def TandaViewCons(request):
    Tanda = bdtandas.objects.all()
    data = {
        'tanda': Tanda
    }
    return render(request, 'constanda.html', data)
#------------------------------------------------
def HoraViewCons(request):
    Horario = bdhorario.objects.all()
    data = {
        'horario': Horario
    }
    return render(request, 'conshora.html', data)
#------------------------------------------------

#================================================
# FORMULARIO    
#================================================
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
              
    return render(request, 'festudiante.html', data)
#--------------------------------------------------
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
              
    return render(request, 'fprofesor.html', data)
#------------------------------------------------
def GruposView(request):
    data = {
        'form': GruposForm()
    }
    if request.method == "POST":
       formulari3=GruposForm(data=request.POST)
       
       if formulari3.is_valid():
          formulari3.save()
          data["mensaje"]="Grupo Guardado"
       else:
          data["form"]="formulario"
              
    return render(request, 'fgrupos.html', data)
#------------------------------------------------
def CursoView(request):
    data = {
        'form': CursoForm()
    }
    if request.method == "POST":
       formulari4=CursoForm(data=request.POST)
       
       if formulari4.is_valid():
          formulari4.save()
          data["mensaje"]="Curso Guardado"
       else:
          data["form"]="formulario"
              
    return render(request, 'fcurso.html', data)
#------------------------------------------------
def MateriaView(request):
    data = {
        'form': MateriaForm()
    }
    if request.method == "POST":
       formulari4=MateriaForm(data=request.POST)
       
       if formulari4.is_valid():
          formulari4.save()
          data["mensaje"]="Materia Guardado"
       else:
          data["form"]="formulario"
              
    return render(request, 'fMateria.html', data)
#------------------------------------------------
def AulasView(request):
    data = {
        'form': AulasForm()
    }
    if request.method == "POST":
       formulari5=AulasForm(data=request.POST)
       
       if formulari5.is_valid():
          formulari5.save()
          data["mensaje"]="Aula Guardada"
       else:
          data["form"]="formulario"
              
    return render(request, 'faulas.html', data)
#------------------------------------------------
def TandaView(request):
    data = {
        'form': TandaForm()
    }
    if request.method == "POST":
       formulari5=AulasForm(data=request.POST)
       
       if formulari5.is_valid():
          formulari5.save()
          data["mensaje"]="Aula Guardada"
       else:
          data["form"]="formulario"
              
    return render(request, 'ftandas.html', data)
#------------------------------------------------
def HorarioView(request):
    data = {
        'form': HorarioForm()
    }
    if request.method == "POST":
       formulari6=HorarioForm(data=request.POST)
       
       if formulari6.is_valid():
          formulari6.save()
          data["mensaje"]="Hoarario Guardada"
       else:
          data["form"]="formulario"
              
    return render(request, 'fhorario.html', data)

#------------------------------------------------
# MRD (Calificaciones)
#------------------------------------------------
def CalificaView(request):
    data = {
        'form': CalificaForm()
    }   
    if request.method == "POST":
       formulari7=CalificaForm(data=request.POST)
       
       if formulari7.is_valid():
          formulari7.save()
          data["mensaje"]="Calificaciones Guardada"
       else:
           data["form"]="formulario"
           
    return render(request, 'fcalifica.html', data)

#------------------------------------------------
# MRD (Inscripciones) 18/02/2026
#------------------------------------------------
def InscricioView(request):
    data = {
        'form': InscricioForm()
    }   
    if request.method == "POST":
       formulari8=InscricioForm(data=request.POST)
       
       if formulari8.is_valid():
          formulari8.save()
          data["mensaje"]="Inscripciones Guardada"
       else:
           data["form"]="formulario"
           
    return render(request, 'finscrip.html', data)

#------------------------------------------------
# MRD (Cobros) 18/02/2026
#------------------------------------------------
def CobrosView(request):
    data = {
        'form': CobrosForm()
    }   
    if request.method == "POST":
       formulari9=CobrosForm(data=request.POST)
       
       if formulari9.is_valid():
          formulari9.save()
          data["mensaje"]="Cobros Guardado"
       else:
           data["form"]="formulario"
           
    return render(request, 'fcobros.html', data)

#------------------------------------------------
def Naveg3View(request):
    return render(request, 'naveg3.html')
#------------------------------------------------
class ProfesorList(ListView):
    model = bdprofesor
    template_name = 'profesor2.html'  
#------------------------------------------------


######################################################
#Listview para eliminar o editar
######################################################

class EstudiantList3(ListView):
    model = bdestudiant
    template_name = 'alumno3.html'
    
    def get_queryset(self):
        return bdestudiant.objects.filter(estatu=True)
        
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context ['titulo'] = 'Elimina_Estudiant'
        return context
    
def EditarEstu(request, pk=0):
     Estud = bdestudiant.objects.get(pk = pk)  

     if request.method == "GET": 
        Form_Estu = ContactoForm(instance=Estud)   
       
        return render(request, 'alumno4.html', {'Estudiante': Estud, 'Form_Estu': Form_Estu})

     if request.method == "POST":
        FormEstu=ContactoForm(data=request.POST, instance=Estud)
       
        if FormEstu.is_valid():
           FormEstu.save()

           return redirect('/consestud/')  
        else:
           FormEstu=ContactoForm(data=request.POST, instance=Estud)
          
        return render(request, 'alumno4.html', {'Estudiante': Estud, 'Form_Estu': Form_Estu})

def EliminarEstu(request, pk):
   Estudiantes = bdestudiant.objects.get(pk = pk)
   Estudiantes.delete()
  
   return redirect('/consestud/')   
#-------------------------------------------

class ProfesorList3(ListView):
    model = bdprofesor
    template_name = 'profesor3.html'
    
    def get_queryset(self):
        return bdprofesor.objects.filter(estatu=True)
        
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context ['titulo'] = 'Elimina_Profesor'
        return context
    
def Editarprof(request, pk=0):
     Profe = bdprofesor.objects.get(pk = pk)  

     if request.method == "GET": 
        Form_Profe = ProfesorForm(instance=Profe)   
       
        return render(request, 'profesor4.html', {'Profesor': Profe, 'Form_Profe': Form_Profe})

     if request.method == "POST":
        FormProfe=ProfesorForm(data=request.POST, instance=Profe)
       
        if FormProfe.is_valid():
           FormProfe.save()

           return redirect('/consprof/')  
        else:
           FormProfe=ProfesorForm(data=request.POST, instance=Profe)
          
        return render(request, 'profesor4.html', {'Profesor': Profe, 'Form_Profe': Form_Profe})

def EliminarProf(request, pk):
   Profesores = bdprofesor.objects.get(pk = pk)
   Profesores.delete()
  
   return redirect('/consprof/')   

#-------------------------------------------
class GruposList3(ListView):
    model = bdgrupos
    template_name = 'grupos3.html'
    
    def get_queryset(self):
        return bdgrupos.objects.filter(estatu=True)
        
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context ['titulo'] = 'Agregar Grupo'
        return context
    
def EditarGrupo(request, pk=0):
     Grupo = bdgrupos.objects.get(pk = pk)  

     if request.method == "GET": 
        Form_Grupo = GruposForm(instance=Grupo)   
       
        return render(request, 'grupos4.html', {'Grupo': Grupo, 'Form_Grupo': Form_Grupo})

     if request.method == "POST":
        FormGrup=GruposForm(data=request.POST, instance=Grupo)
       
        if FormGrup.is_valid():
           FormGrup.save()

           return redirect('/consgrupo/')  
        else:
           FormGrup=GruposForm(data=request.POST, instance=Grupo)
          
        return render(request, 'grupos4.html', {'Grupo': Grupo, 'Form_Grupo': Form_Grupo})   

def EliminarGrupo(request, pk):
   Grupos = bdgrupos.objects.get(pk = pk)
   Grupos.delete()
  
   return redirect('/consgrupo/')   

#-------------------------------------------
class CursoList3(ListView):
    model = bdcurso
    template_name = 'curso3.html'
    
    def get_queryset(self):
        return bdcurso.objects.filter(estatu=True)
        
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context ['titulo'] = 'Agregar Curso'
        return context
    
def EditarCurso(request, pk=0):
     Curso = bdcurso.objects.get(pk = pk)  

     if request.method == "GET": 
        Form_Curso = CursoForm(instance=Curso)   
       
        return render(request, 'curso4.html', {'Curso': Curso, 'Form_Curso': Form_Curso})

     if request.method == "POST":
        FormCurs=CursoForm(data=request.POST, instance=Curso)
       
        if FormCurs.is_valid():
           FormCurs.save()

           return redirect('/conscurso/')  
        else:
           FormCurs=CursoForm(data=request.POST, instance=Curso)
          
        return render(request, 'Curso4.html', {'Curso': Curso, 'Form_Curso': Form_Curso})   

def EliminarCurso(request, pk):
   Curso = bdcurso.objects.get(pk = pk)
   Curso.delete()
  
   return redirect('/conscurso/')   

#-------------------------------------------
class MateriaList3(ListView):
    model = bdmateria
    template_name = 'materia3.html'
    
    def get_queryset(self):
        return bdmateria.objects.filter(estatu=True)
        
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context ['titulo'] = 'Agregar Materia'
        return context
    
def EditarMateria(request, pk=0):
     Materia = bdmateria.objects.get(pk = pk)  

     if request.method == "GET": 
        Form_Materia = MateriaForm(instance=Materia)   
       
        return render(request, 'materia4.html', {'Materia': Materia, 'Form_Materia': Form_Materia})

     if request.method == "POST":
        FormMate=MateriaForm(data=request.POST, instance=Materia)
       
        if FormMate.is_valid():
           FormMate.save()

           return redirect('/consmater/')  
        else:
           FormMate=MateriaForm(data=request.POST, instance=Materia)
          
        return render(request, 'Materia4.html', {'materia': Materia, 'Form_Materia': Form_Materia})   

def EliminarMateria(request, pk):
   Materia = bdmateria.objects.get(pk = pk)
   Materia.delete()
  
   return redirect('/consmater/')   

#-------------------------------------------
class AulasList3(ListView):
    model = bdaulas
    template_name = 'aulas3.html'
    
    def get_queryset(self):
        return bdaulas.objects.filter(estatu=True)
        
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context ['titulo'] = 'Agregar Aulas'
        return context
    
def EditarAulas(request, pk=0):
     Aulas = bdaulas.objects.get(pk = pk)  

     if request.method == "GET": 
        Form_Aulas = AulasForm(instance=Aulas)   
       
        return render(request, 'aulas4.html', {'Aulas': Aulas, 'Form_Aulas': Form_Aulas})

     if request.method == "POST":
        FormAulas=AulasForm(data=request.POST, instance=Aulas)
       
        if FormAulas.is_valid():
           FormAulas.save()

           return redirect('/consaulas/')  
        else:
           FormMate=AulasForm(data=request.POST, instance=Aulas)
          
        return render(request, 'aulas4.html', {'aulas': Aulas, 'Form_Aulas': Form_Aulas})   

def EliminarAulas(request, pk):
   Aulas = bdaulas.objects.get(pk = pk)
   Aulas.delete()
  
   return redirect('/consaulas/')   

#-------------------------------------------
class TandasList3(ListView):
    model = bdtandas
    template_name = 'tandas3.html'
    
    def get_queryset(self):
        return bdtandas.objects.filter(estatu=True)
        
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context ['titulo'] = 'Agregar Aulas'
        return context
    
def EditarTandas(request, pk=0):
     Tandas = bdtandas.objects.get(pk = pk)  

     if request.method == "GET": 
        Form_Tandas = TandaForm(instance=Tandas)   
       
        return render(request,  'tandas4.html', {'Tandas': Tandas, 'Form_Tandas': Form_Tandas})

     if request.method == "POST":
        FormTand=TandaForm(data=request.POST, instance=Tandas)
       
        if FormTand.is_valid():
           FormTand.save()

           return redirect('/constandas/')  
        else:
           FormTand=AulasForm(data=request.POST, instance=Tandas)
          
        return render(request, 'tandas4.html', {'tandas': Tandas, 'Form_Tandas': Form_Tandas})   

def EliminarTandas(request, pk):
   Tandas = bdtandas.objects.get(pk = pk)
   Tandas.delete()
  
   return redirect('/constandas/')   

#-------------------------------------------
class HorarioList3(ListView):
    model = bdhorario
    template_name = 'horar3.html'
    
    def get_queryset(self):
        return bdhorario.objects.filter(estatu=True)
        
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context ['titulo'] = 'Agregar Horario'
        return context
    
def EditarHorar(request, pk=0):
     Horario = bdhorario.objects.get(pk = pk)  

     if request.method == "GET": 
        Form_Horario = HorarioForm(instance=Horario)   
       
        return render(request,  'horar4.html', {'Horario': Horario, 'Form_Horario': Form_Horario})

     if request.method == "POST":
        FormHorar=HorarioForm(data=request.POST, instance=Horario)
       
        if FormHorar.is_valid():
           FormHorar.save()

           return redirect('/conshorar/')  
        else:
           FormHorar=HorarioForm(data=request.POST, instance=Horario)
          
        return render(request, 'horar.html', {'tandas': Horario, 'Form_Tandas': Form_Horario})   

def EliminarHorar(request, pk):
   Horar = bdhorario.objects.get(pk = pk)
   Horar.delete()
  
   return redirect('/conshorar/')   
######################################################



