from django.urls import path
#from inscr.views import ProfesorList, ProfesorList3, GruposList3, CursoList3
from .views import EstudiantList3, ProfesorList3, GruposList3, CursoList3, MateriaList3, AulasList3, TandasList3, HorarioList3
from . import views


urlpatterns = [
    #-------------------------------------------------------------
    # Formulario
    #-------------------------------------------------------------
    path('', views.inscview, name='Inscripcion'),
    path('alumnos/', views.ins2view, name='Alumnos'),  
    path('festudiantes/', views.EstudianteView, name='Estudiantes'), 
    path('fprofesores/', views.ProfesorView, name='Profesores'), 
    path('fgrupos/', views.GruposView, name='Grupos'), 
    path('fcurso/', views.CursoView, name='Curso'), 
    path('fmateria/', views.MateriaView, name='Materia'), 
    path('faulas/', views.AulasView, name='Aulas'), 
    path('ftandas/', views.TandaView, name='Tandas'), 
    path('fmateria/', views.MateriaView, name='Materia'), 
    path('fhorario/', views.HorarioView, name='Horario'),  
    path('fcalifica/', views.CalificaView, name='Calificaciones'),
    path('finscrip/', views.InscricioView, name='Inscripciones'), 

    path('fcobros/', views.CobrosView, name='Cobros'), 
    #-------------------------------------------------------------
    # Listado
    #-------------------------------------------------------------
    path('menu03/', views.Naveg3View, name='Menu03'), 
    path('listestu/', views.EstViewCons, name='ListadoEstudiante'), 
    path('listprof/', views.ProfViewCons, name='ListadoProfesor'), 
    path('listgrup/', views.GrupViewCons, name='ListadoGrupo'), 
    path('listcurs/', views.CursViewCons, name='ListadoCurso'),
    path('listmate/', views.MatViewCons, name='Listadomateria'),
    path('listaula/', views.AulaViewCons, name='Listadoaula'),
    path('listanda/', views.TandaViewCons, name='Listadotanda'),
    path('listhora/', views.HoraViewCons, name='Listadohorario'),
    
    #-------------------------------------------------------------
    # Consulta de Editar y Eliminar
    #-------------------------------------------------------------
    path('consestud/', views.EstudiantList3.as_view(), name='Estudiantes'),   
    path('consprof/', views.ProfesorList3.as_view(), name='Profesores'),
    path('consgrupo/', views.GruposList3.as_view(), name='Grupos'),
    path('conscurso/', views.CursoList3.as_view(), name='Curso'),
    path('consmater/', views.MateriaList3.as_view(), name='Materia'),
    path('consaulas/', views.AulasList3.as_view(), name='Aulas'),
    path('constandas/', views.TandasList3.as_view(), name='Tandas'),
    path('conshorar/', views.HorarioList3.as_view(), name='Horario'),

    #--------------------------------------------------------------
    path('EliminaEstu/<int:pk>', views.EliminarEstu, name="EliminarEstu"),
    path('EditaEstu/<int:pk>', views.EditarEstu, name="EditarEstu"),  
    path('EliminaProf/<int:pk>', views.EliminarProf, name="EliminarProfesor"),
    path('EditaProf/<int:pk>', views.Editarprof, name="EditarProfesos"), 
    path('Eliminagrupo/<int:pk>', views.EliminarGrupo, name="EliminarGrupo"),
    path('Editagrupo/<int:pk>', views.EditarGrupo, name="EditarGrupo"),
    path('Eliminacurso/<int:pk>', views.EliminarCurso, name="EliminarCurso"),
    path('Editacurso/<int:pk>', views.EditarCurso, name="EditarCurso"), 
    path('Eliminamater/<int:pk>', views.EliminarMateria, name="EliminarMateria"),
    path('Editamater/<int:pk>', views.EditarMateria, name="EditarMateria"), 
    path('Eliminaaulas/<int:pk>', views.EliminarAulas, name="EliminarAulas"),
    path('Editaaulas/<int:pk>', views.EditarAulas, name="EditarAulas"), 
    path('Eliminatandas/<int:pk>', views.EliminarTandas, name="EliminarTandas"),
    path('Editatandas/<int:pk>', views.EditarTandas, name="EditarTandas"), 
    path('Eliminahorar/<int:pk>', views.EliminarHorar, name="EliminarHorario"),
    path('Editahorar/<int:pk>', views.EditarHorar, name="EditarHorario"), 
    #--------------------------------------------------------------
]
