from django.contrib import admin
from .models import bdestudiant,  bdprofesor, bdgrupos, bdcurso, bdmateria, bdaulas, bdtandas, bdhorario, bdcalifica, bdinscripcio, bdcobros

class EstudianteAdmin(admin.ModelAdmin):
    list_display = ['codalu','nombre','direcc','genero','cursos','pagome','estatu']
    search_fields = ['nombre']
    list_per_page = 15
   
admin.site.register(bdestudiant, EstudianteAdmin) 


class ProfesorAdmin(admin.ModelAdmin):
    list_display = ['codpro','nombre','direcc','telere','telece','cedula','sueldo','estatu']
    search_fields = ['nombre']
    list_per_page = 15
    
admin.site.register(bdprofesor, ProfesorAdmin)


class GruposAdmin(admin.ModelAdmin):
    list_display = ['codgru','nombre','codpro','codhor','fecini','fecfin','mincan','condic','estatu']
    search_fields = ['nombre']
    list_per_page = 15
    
admin.site.register(bdgrupos, GruposAdmin)


class CursoAdmin(admin.ModelAdmin):
    list_display = ['codcur','nombre','facult','estatu']
    search_fields = ['nombre']
    list_per_page = 15
    
admin.site.register(bdcurso, CursoAdmin)


class MateriaAdmin(admin.ModelAdmin):
    list_display = ['codmat','nombre','credit','estatu']
    search_fields = ['nombre']
    list_per_page = 15
    
admin.site.register(bdmateria, MateriaAdmin)


class AulasAdmin(admin.ModelAdmin):
    list_display = ['codaul','nombre','ubicac','estatu']
    search_fields = ['nombre']
    list_per_page = 15
    
admin.site.register(bdaulas, AulasAdmin)


class TandasAdmin(admin.ModelAdmin):
    list_display = ['codtan','nombre','estatu']
    search_fields = ['nombre']
    list_per_page = 15
    
admin.site.register(bdtandas, TandasAdmin)


class HorarioAdmin(admin.ModelAdmin):
    list_display = ['codhor','nombre','estatu']
    search_fields = ['nombre']
    list_per_page = 15
    
admin.site.register(bdhorario, HorarioAdmin)

                    
class CalificaAdmin(admin.ModelAdmin):   
    list_display = ['estudi','profes','grupos','materi','fecreg','notas1','notas2','notas3','notas4','notas5','notas6','estatu']
    search_fields = ['estudi']
    list_per_page = 15
 
admin.site.register(bdcalifica, CalificaAdmin)


class InscripAdmin(admin.ModelAdmin):   
        list_display = ['factur','codalu','codpro','codgru','codmat','codhor','feccob','montos','concep','tipofa','cajero','estatu']
        search_fields = ['factur']
        list_per_page = 15      
 
admin.site.register(bdinscripcio, InscripAdmin)


class CobrosAdmin(admin.ModelAdmin):   
        list_display = ['secuen','factur','codalu','montos','feccob','concep','tipofa','cajero','estatu']
        search_fields = ['secuen']
        list_per_page = 15      
 
admin.site.register(bdcobros, CobrosAdmin)





