from django.db import models

class bdestudiant(models.Model):
  codigo = models.CharField(max_length=9, null=False, verbose_name="Entre el Codido:")
  nombre = models.CharField(max_length=40, null=False, verbose_name="Entre el Nombre:")
  direcc = models.CharField(max_length=40, null=False, verbose_name="Entre el Direccion:")
  telere = models.CharField(max_length=13, null=False, verbose_name="Entre el Telefono Residencial:")
  telece = models.CharField(max_length=13, null=False, verbose_name="Entre el Telefono Celular:")
  cedula = models.CharField(max_length=13, null=False, verbose_name="Entre el Cedula:")
  ocupac = models.CharField(max_length=20, null=False, verbose_name="Entre la Ocupacion:")
  fechan = models.DateField(null=False, verbose_name="Entre la Fecha de Nacimientos")
  cursos = models.CharField(max_length=3, null=False, verbose_name="Entre el Curso:")
  genero = models.CharField(max_length=1, null=False, verbose_name="Entre el Genero:")
  fotoal = models.ImageField(upload_to='Alumnos', null=True, blank=True)
  pagome = models.DecimalField(max_digits=13, decimal_places=2, null=False, verbose_name="Entre el Pago:")
  fechar = models.DateTimeField(auto_now_add=True)
  usuari = models.CharField(max_length=3)
  estatu = models.BooleanField()
  
  #class Meta:
  #  fields = ['codigo','nombre','direcc','fotoal','telere','telece','cedula','genero','cursos','pagome']
  # ordering = ['codigo']
    
    
class bdprofesor(models.Model):
  codigo = models.CharField(max_length=3, null=False, verbose_name="Entre el Codido:")
  nombre = models.CharField(max_length=40, null=False, verbose_name="Entre el Nombre:")
  direcc = models.CharField(max_length=40, null=False, verbose_name="Entre el Direccion:")
  telere = models.CharField(max_length=13, null=False, verbose_name="Entre el Telefono Residencial:")
  telece = models.CharField(max_length=13, null=False, verbose_name="Entre el Telefono Celular:")
  cedula = models.CharField(max_length=13, null=True, verbose_name="Entre el Cedula:")
  fechan = models.DateField(null=False, verbose_name="Entre la Fecha de Nacimientos:")
  fechin = models.DateField(null=False, verbose_name="Entre la Fecha de Ingreso:")
  genero = models.CharField(max_length=1, null=False, verbose_name="Entre el Genero:")
  fotopr = models.ImageField(upload_to='Profesor', null=False, blank=False)
  areaes = models.CharField(max_length=25, null=False, verbose_name="Entre el Area:")
  sueldo = models.DecimalField(max_digits=13, decimal_places=2, null=False, verbose_name="Entre el Sueldo:")
  fechar = models.DateTimeField(auto_now_add=True)
  usuari = models.CharField(max_length=3)
  estatu = models.BooleanField()
  
  #class Meta:
  #  fields = ['codigo','nombre','direc','fotopr','areas','telere','telece','cedula','genero','sueldo']
  #  #ordering = ['codigo']
    
#option1=[
# [1, 'Pago'],
# [2, 'Ajuste ']
# ]
class bdcobros(models.Model):
  secuen = models.CharField(max_length=9, verbose_name="Secuencia")
  #secuen = models.AutoField()
  #secuen = models.IntegerField()
  factur = models.CharField(max_length=8, null=False, verbose_name="Entre La Factura:")
  codalu = models.CharField(max_length=9, null=False, verbose_name="Entre el Codido del Alumno:")
  montos = models.DecimalField(max_digits=13, decimal_places=2, null=False, verbose_name="Entre el Monto:")
  feccob = models.DateField(null=False, verbose_name="Entre la Fecha del Cobro:")
  concep = models.TextField(max_length=50, null=False, verbose_name="Entre el Concepto:")
  tipofa = models.IntegerField(verbose_name="Entre Tipo de Pago")
  cajero = models.CharField(max_length=3, null=False, verbose_name="Entre el Cajero:") 
  fechar = models.DateTimeField(auto_now_add=True)
  usuari = models.CharField(max_length=3)
  estatu = models.BooleanField()
  
  #class Meta:
  #  fields = ['secuen','factur','codalu','feccob','montos','concep','tipopa','cajero']
  #  #ordering = ['secuen']
  
#option2=[
# [1, 'Factura'],
# [2, 'Ajuste ']
#]
class bdfacturas(models.Model):
  #secuen = models.AutoField()
  secuen = models.CharField(max_length=9, verbose_name="Secuencia")
  factur = models.CharField(max_length=8, null=False, verbose_name="Entre La Factura:")
  codalu = models.CharField(max_length=9, null=False, verbose_name="Entre el Codido del Alumno:")
  codpro = models.CharField(max_length=3, null=False, verbose_name="Entre el Codido del Profesor:")
  montos = models.DecimalField(max_digits=13, decimal_places=2, null=False, verbose_name="Entre el Monto:")
  feccob = models.DateField(null=False, verbose_name="Entre la Fecha del Cobro:")
  concep = models.TextField(max_length=50, null=False, verbose_name="Entre el Concepto:")
  tipofa = models.IntegerField(verbose_name="Entre Tipo de Factura")
  cajero = models.CharField(max_length=3, null=False, verbose_name="Entre el Cajero:") 
  fechar = models.DateTimeField(auto_now_add=True)
  usuari = models.CharField(max_length=3)
  estatu = models.BooleanField()
  
  #class Meta:
  #  fields = ['secuen','factur','codalu','codpro','feccob','montos','concep','tipofa','cajero']
  #  #ordering = ['secuen']   
    
      
class bdaulas(models.Model):
  codaul = models.AutoField()
  nombre = models.CharField(max_length=40, null=False, verbose_name="Entre el Nombre del aula:")
  ubicac = models.CharField(max_length=30, null=False, verbose_name="Entre la Ubicacion del aula:") 
  fechar = models.DateTimeField(auto_now_add=True)
  usuari = models.CharField(max_length=3)
  estatu = models.BooleanField()
  
  #class Meta:
  #  fields = ['codaul','nombre','ubicac']
  #  #ordering = ['codaul']    
    

class bdcalifica(models.Model):
  #secenc = models.AutoField()
  secuen = models.CharField(max_length=9, verbose_name="Secuencia")
  codalu = models.CharField(max_length=9, null=False, verbose_name="Entre el Codido del Alumno:")
  codpro = models.CharField(max_length=3, null=False, verbose_name="Entre el Codido del Profesor:")  
  codgru = models.CharField(max_length=3, null=False, verbose_name="Entre el Codido del Grupo:")  
  codmat = models.CharField(max_length=3, null=False, verbose_name="Entre el Codido del Grupo:")  
  fecreg = models.DateField(null=False, verbose_name="Entre la Fecha del Registro:")
  notas1 = models.IntegerField(max_length=2, verbose_name='Entre la Calificacion')
  notas2 = models.IntegerField(max_length=2, verbose_name='Entre la Calificacion')
  notas3 = models.IntegerField(max_length=2, verbose_name='Entre la Calificacion')
  notas4 = models.IntegerField(max_length=2, verbose_name='Entre la Calificacion')
  notas5 = models.IntegerField(max_length=2, verbose_name='Entre la Calificacion')
  notas6 = models.IntegerField(max_length=2, verbose_name='Entre la Calificacion') 
  fechar = models.DateTimeField(auto_now_add=True)
  usuari = models.CharField(max_length=3)
  estatu = models.BooleanField()
  
  #class Meta:
  #  fields = ['secuen','codalu','codpro','codgru','codmat','fecreg','notas1','notas2','notas3','notas4','notas5','notas6']
  #  #ordering = ['codalu'] 
       
     
class bdmateria(models.Model):
  codmat = models.AutoField()
  nombre = models.CharField(max_length=40, null=False, verbose_name="Entre el Nombre de la Materia:")
  credit = models.IntegerField(max_length=3, null=False, verbose_name="Entre el Credito:") 
  fechar = models.DateTimeField(auto_now_add=True)
  usuari = models.CharField(max_length=3)
  estatu = models.BooleanField()
  
  #class Meta:
  #  fields = ['codmat','nombre','credit']
  #  #ordering = ['codmat']   
    
    
class bdgrupos(models.Model):
  codgru = models.AutoField()
  nombre = models.CharField(max_length=50, null=False, verbose_name="Entre el Nombre del Grupo:")
  codpro = models.CharField(max_length=3, null=False, verbose_name="Entre el Codido del Profesor:")
  codhor = models.CharField(max_length=20, null=False, verbose_name="Entre el Horario del Grupo:")
  fecini = models.DateField(null=False, verbose_name="Entre la Fecha Inicial del Grupo:")
  fecfin = models.DateField(null=False, verbose_name="Entre la Fecha Final del Grupo:")
  mincan = models.IntegerField(max_length=2, verbose_name="Entre la cantidad de estudiante minima del grupo")
  condic = models.BooleanField(verbose_name="Condicion del grupo (Abierto o Cerrado)")
  fechar = models.DateTimeField(auto_now_add=True)
  usuari = models.CharField(max_length=3)
  estatu = models.BooleanField()
  
  #class Meta:
  #  fields = ['codgru','nombre','codpro','codhor','fecini','fecfin','mincan','condic']
  #  #ordering = ['codgru']       
 

class bdhorario(models.Model):
  codhor = models.AutoField()
  nombre = models.CharField(max_length=50, null=False, verbose_name="Entre el Nombre de la Materia:")
  fechar = models.DateTimeField(auto_now_add=True)
  usuari = models.CharField(max_length=3)
  estatu = models.BooleanField()
  
  #class Meta:
  #  fields = ['codmat','nombre']
  #  #ordering = ['codmat']   
       
    
class bdcurso(models.Model):
  codcur = models.AutoField()
  nombre = models.CharField(max_length=50, null=False, verbose_name="Entre el Nombre de la Materia:")
  facult = models.CharField(max_length=50, null=False, verbose_name="Entre la facultad:")
  fechar = models.DateTimeField(auto_now_add=True)
  usuari = models.CharField(max_length=3)
  estatu = models.BooleanField()
  
  #class Meta:
  #  fields = ['codcurt','nombre','facult']
  #  #ordering = ['codcur']   
    

class bdcierre(models.Model):
  findia = models.DateField(null=False, verbose_name="Entre la Fecha del Fin de Dia:")
  fechar = models.DateTimeField(auto_now_add=True)
  usuari = models.CharField(max_length=3)
  estatu = models.BooleanField()
  
  #class Meta:
  #  fields = ['findia']
   
   
class bdhistfact(models.Model):
  secuen = models.AutoField()
  factur = models.CharField(max_length=8, null=False, verbose_name="Entre La Factura:")
  codalu = models.CharField(max_length=9, null=False, verbose_name="Entre el Codido del Alumno:")
  codpro = models.CharField(max_length=3, null=False, verbose_name="Entre el Codido del Profesor:")
  montos = models.DecimalField(max_digits=13, decimal_places=2, null=False, verbose_name="Entre el Monto:")
  feccob = models.DateField(null=False, verbose_name="Entre la Fecha del Cobro:")
  concep = models.TextField(max_length=50, null=False, verbose_name="Entre el Concepto:")
  tipofa = models.CharField(max_length=1, null=False, verbose_name="Entre el Tipo de Factura:") 
  cajero = models.CharField(max_length=3, null=False, verbose_name="Entre el Cajero:") 
  fechar = models.DateTimeField(auto_now_add=True)
  usuari = models.CharField(max_length=3)
  estatu = models.BooleanField()
  
  #class Meta:
  #  fields = ['secuen','factur','codalu','codpro','feccob','montos','concep','tipofa','cajero']
    

class bdhistcobr(models.Model):
  secuen = models.AutoField()
  factur = models.CharField(max_length=8, null=False, verbose_name="Entre La Factura:")
  codalu = models.CharField(max_length=9, null=False, verbose_name="Entre el Codido del Alumno:")
  montos = models.DecimalField(max_digits=13, decimal_places=2, null=False, verbose_name="Entre el Monto:")
  feccob = models.DateField(null=False, verbose_name="Entre la Fecha del Cobro:")
  concep = models.TextField(max_length=50, null=False, verbose_name="Entre el Concepto:")
  tipopa = models.CharField(max_length=1, null=False, verbose_name="Entre el Tipo de Cobro:")
  cajero = models.CharField(max_length=3, null=False, verbose_name="Entre el Cajero:") 
  fechar = models.DateTimeField(auto_now_add=True)
  usuari = models.CharField(max_length=3)
  estatu = models.BooleanField()
  
  #class Meta:
  #  fields = ['secuen','factur','codalu','feccob','montos','concep','tipopa','cajero']
    
    
class bdtandas(models.Model):
  codtan = models.AutoField()
  nombre = models.CharField(max_length=50, null=False, verbose_name="Entre el Nombre de la Tanda:")
  fechar = models.DateTimeField(auto_now_add=True)
  usuari = models.CharField(max_length=3)
  estatu = models.BooleanField()
  
  #class Meta:
  #  fields = ['codtan','nombre']
  #  #ordering = ['codtan']   
    
class bdsecuencia(models.Model):
  estudi = models.IntegerField
  profes = models.IntegerField
  factur = models.IntegerField
  cobros = models.IntegerField
  aulass = models.IntegerField
  grupos = models.IntegerField
  materi = models.IntegerField
  horari = models.IntegerField
  tandas = models.IntegerField
  cursos = models.IntegerField
  inscri = models.IntegerField
  salida = models.IntegerField
  transa = models.IntegerField
  cajero = models.IntegerField
  estatu = models.BooleanField()
  
  #class Meta:
  #  fields = ['estudi','profes','factur','cobros','aulass','grupos','materi','horari','tandas','cursos','inscri','salida','transa','cajero']
      
class bdinscripcio(models.Model):
  secuen = models.AutoField()
  factur = models.CharField(max_length=8, null=False, verbose_name="Entre La Factura:")
  codalu = models.CharField(max_length=9, null=False, verbose_name="Entre el Codido del Alumno:")
  codpro = models.CharField(max_length=3, null=False, verbose_name="Entre el Codido del Profesor:")
  codgru = models.CharField(max_length=3, null=False, verbose_name="Entre el Codido del Grupo:")  
  codmat = models.CharField(max_length=3, null=False, verbose_name="Entre el Codido del Materia:")  
  codhor = models.CharField(max_length=3, null=False, verbose_name="Entre el Codido del Horario:") 
  montos = models.DecimalField(max_digits=13, decimal_places=2, null=False, verbose_name="Entre el Monto:")
  feccob = models.DateField(null=False, verbose_name="Entre la Fecha del Cobro:")
  concep = models.TextField(max_length=50, null=False, verbose_name="Entre el Concepto:")
  tipofa = models.TextField(max_length=1, verbose_name="Entre Tipo de Factura") 
  cajero = models.CharField(max_length=3, null=False, verbose_name="Entre el Cajero:") 
  fechar = models.DateTimeField(auto_now_add=True)
  usuari = models.CharField(max_length=3)
  estatu = models.BooleanField()
  
  #class Meta:
  #  fields = ['secuen','factur','codalu','codpro','codgru','codmat','codhor','montos','concep','tipofa','cajero']
  #  #ordering = ['secuen']       
    
class bdsalida(models.Model):
  numsal = models.AutoField()
  concep = models.CharField(max_length=50, null=False, verbose_name="Entre el Nombre de la Tanda:")
  montos = models.DecimalField(max_digits=13, decimal_places=2, null=False, verbose_name="Entre el Monto:")
  fecsal = models.DateField(null=False, verbose_name="Entre la Fecha de la Salida:") 
  cuenta = models.CharField(max_length=6, null=False, verbose_name="Entre la cuenta de la alida:")
  cajero = models.CharField(max_length=3, null=False, verbose_name="Entre el Cajero:") 
  fechar = models.DateTimeField(auto_now_add=True)
  usuari = models.CharField(max_length=3)
  estatu = models.BooleanField()
  
  #class Meta:
  #  fields = ['salnum','concep','moontos','fecsal','cuenta','cajero']
  #  #ordering = ['secuen']       
    
class bdcajero(models.Model):
  codcaj = models.AutoField()
  nombre = models.CharField(max_length=40, null=False, verbose_name="Entre el Nombre de la Materia:")
  nivelc = models.IntegerField(max_length=1, null=False, verbose_name="Entre el nivel de acceso:")
  feccre = models.DateField(null=False, verbose_name="Entre la Fecha del Registro:")
  fechar = models.DateTimeField(auto_now_add=True)
  usuari = models.CharField(max_length=3)
  estatu = models.BooleanField()
  
  #class Meta:
  #  fields = ['codccaj','nombre','nivelc','feccre']
  #  #ordering = ['codcaj']   
    
class bdempresa(models.Model):
  codemp = models.AutoField()
  nombre = models.CharField(max_length=100, null=False, verbose_name="Entre el Nombre de la Empresa:")
  direcc = models.CharField(max_length=100, null=False, verbose_name="Entre la direccion  de la Empresa:")
  dire02 = models.CharField(max_length=100, null=False, verbose_name="Entre la direccion  de la Empresa:")
  telefo = models.CharField(max_length=13, null=False, verbose_name="Entre el Numero de telefono:")
  tele02 = models.CharField(max_length=13, null=False, verbose_name="Entre otro numero de telefono:")
  correo = models.EmailField("Entre el Coreo electronico", null=False)
  RegRNC = models.CharField(max_length=13, null=False, verbose_name="Entre el RNC. de la Empresa:")
  nivelc = models.IntegerField(max_length=1, null=False, verbose_name="Entre el nivel de acceso:")
  feccre = models.DateField(null=False, verbose_name="Entre la Fecha del Registro:")
  fechar = models.DateTimeField(auto_now_add=True)
  usuari = models.CharField(max_length=3)
  estatu = models.BooleanField()
  
  #class Meta:
  #  fields = ['codemp','nombre','direcc','dire02','telefo','tele02','correo','regRNC','nivelc','feccre']
  #  #ordering = ['codemp']       