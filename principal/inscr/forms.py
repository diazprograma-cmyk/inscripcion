from django import forms
from .models import bdestudiant, bdprofesor, bdgrupos, bdcurso, bdmateria, bdaulas, bdtandas, bdhorario, bdcalifica, bdinscripcio, bdcobros

class ContactoForm(forms.ModelForm):
    
    class Meta:
        model=bdestudiant
        fields =['codalu','nombre','direcc','telere','telece','cedula','ocupac','fechan','cursos','genero','pagome','fotoal']
        
       
class ProfesorForm(forms.ModelForm):
    
    class Meta:
        model=bdprofesor
        fields = ['codpro','nombre','direcc','areass','telere','telece','cedula','sexoss','sueldo','fotopr','estatu']
        
class GruposForm(forms.ModelForm):
    
    class Meta:
        model=bdgrupos
        fields = ['codgru','nombre','codpro','codhor','fecini','fecfin','mincan','condic','estatu']
        

class CursoForm(forms.ModelForm):
    
    class Meta:
        model=bdcurso
        fields = ['codcur','nombre','facult','estatu']


class MateriaForm(forms.ModelForm):
    
    class Meta:
        model=bdmateria
        fields = ['codmat','nombre','credit','estatu']


class AulasForm(forms.ModelForm):
    
    class Meta:
        model=bdaulas
        fields = ['codaul','nombre','ubicac','estatu']        
        

class TandaForm(forms.ModelForm):
    
    class Meta:
        model=bdtandas
        fields = ['codtan','nombre','estatu']   
                

class HorarioForm(forms.ModelForm):
    
    class Meta:
        model=bdhorario
        fields = ['codhor','nombre','estatu'] 


class CalificaForm(forms.ModelForm):

       class Meta:
         model = bdcalifica
        
         fields = [
            'estudi','profes','grupos','materi',
            'fecreg','notas1','notas2','notas3',
            'notas4','notas5','notas6','estatu'
         ]
         widgets = {
            'estudi': forms.Select(attrs={'class':'form-control'}),
            'profes': forms.Select(attrs={'class':'form-control'}),
            'grupos': forms.Select(attrs={'class':'form-control'}),
            'materi': forms.Select(attrs={'class':'form-control'}),
            'fecreg': forms.DateInput(attrs={'type':'date','class':'form-control'}),
            'notas1': forms.NumberInput(attrs={'class':'form-control'}),
            'notas2': forms.NumberInput(attrs={'class':'form-control'}),
            'notas3': forms.NumberInput(attrs={'class':'form-control'}),
            'notas4': forms.NumberInput(attrs={'class':'form-control'}),
            'notas5': forms.NumberInput(attrs={'class':'form-control'}),
            'notas6': forms.NumberInput(attrs={'class':'form-control'}),
            'estatu': forms.CheckboxInput(attrs={'class':'form-check-input'}),
        }
         
class InscricioForm(forms.ModelForm):
    
    class Meta:
        model = bdinscripcio
        fields = ['factur','codalu','codpro','codgru','codmat','codhor','cajero','feccob','montos','concep','tipofa','estatu']
            
        widgets = {
            'factur': forms.Select(attrs={'class':'form-control'}),
            'codalu': forms.Select(attrs={'class':'form-control'}),
            'codpro': forms.Select(attrs={'class':'form-control'}),
            'codgru': forms.Select(attrs={'class':'form-control'}),
            'codmat': forms.Select(attrs={'class':'form-control'}),            
            'codhor': forms.Select(attrs={'class':'form-control'}),
            'cajero': forms.Select(attrs={'class':'form-control'}),
            'feccob': forms.DateInput(attrs={'type':'date','class':'form-control'}),
            #'montos': forms.Select(attrs={'class':'form-control'}),            
            'montos': forms.NumberInput(attrs={'class':'form-control'}),
            'concep': forms.Select(attrs={'class':'form-control'}),            
            'tipofa': forms.Select(attrs={'class':'form-control'}),            
            'estatu': forms.CheckboxInput(attrs={'class':'form-check-input'}),
        }
      
class CobrosForm(forms.ModelForm):
    
    class Meta:
        model = bdcobros
        fields = ['factur','codalu','feccob','montos','concep','tipofa','cajero','estatu']
          
        widgets = {
            'factur': forms.Select(attrs={'class':'form-control'}),
            'codalu': forms.Select(attrs={'class':'form-control'}),
            'feccob': forms.DateInput(attrs={'type':'date','class':'form-control'}),
            #'montos': forms.Select(attrs={'class':'form-control'}), 
            'montos': forms.NumberInput(attrs={'class':'form-control'}),
            'concep': forms.Select(attrs={'class':'form-control'}), 
            'tipofa': forms.Select(attrs={'class':'form-control'}),            
            'cajero': forms.Select(attrs={'class':'form-control'}),           
            'estatu': forms.CheckboxInput(attrs={'class':'form-check-input'}),
        } 