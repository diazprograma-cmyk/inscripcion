from django import form
from .models import estudiante

class estudianteform(form.ModelForm):
    
    class meta:
        model = estudiante
        #fields=__all__
        fields = ['codigo','nombre','direc','fotoal','telere','telece','cedula','genero','cursos']
