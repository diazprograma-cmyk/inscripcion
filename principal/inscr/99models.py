from django.db import models

class bdestudiant(models.Model):
    codigo = models.CharField(max_length=9, null=False, verbose_name="Codido")
    nombre = models.CharField(max_length=40, null=False, verbose_name="Nombre")
    direcc = models.CharField(max_length=40, null=False, verbose_name="Direccion")
    telere = models.CharField(max_length=13, null=False, verbose_name="Telefono Residencial")
    telece = models.CharField(max_length=13, null=False, verbose_name="Telefono Celular")
    cedula = models.CharField(max_length=13, null=False, verbose_name="Cedula")
    ocupac = models.CharField(max_length=20, null=False, verbose_name="Ocupacion")
    fechan = models.DateField(null=False, verbose_name="Fecha Nacimientos")
    cursos = models.CharField(max_length=3, null=False, verbose_name="Curso")
    genero = models.CharField(max_length=1, null=False, verbose_name="Genero")
    pagome = models.DecimalField(max_digits=13, decimal_places=2, null=False, verbose_name="Pago")
    fotoal = models.ImageField(upload_to='Alumnos', null=True, blank=True, verbose_name="Foto Estudiante")
    fechar = models.DateTimeField(auto_now_add=True)
    usuari = models.CharField(max_length=3, null=True)
    estatu = models.BooleanField(null=True)
  
class Meta:
    fields = ['codigo','nombre','direcc','fotoal','telere','telece','cedula','genero','cursos','pagome','estatu']
    ordering = ['codigo']
    
    
class bdprofesor(models.Model):
    codigo = models.CharField(max_length=3, null=False, verbose_name="Codido:")
    nombre = models.CharField(max_length=40, null=False, verbose_name="Nombre:")
    direcc = models.CharField(max_length=40, null=False, verbose_name="Direccion:")
    telere = models.CharField(max_length=13, null=False, verbose_name="Telefono Residencial:")
    telece = models.CharField(max_length=13, null=False, verbose_name="Telefono Celular:")
    cedula = models.CharField(max_length=13, null=True, verbose_name="Cedula:")
    fechan = models.DateField(null=False, verbose_name="Fecha de Nacimientos:")
    fechin = models.DateField(null=False, verbose_name="Fecha de Ingreso:")
    genero = models.CharField(max_length=1, null=False, verbose_name="Genero:")
    fotopr = models.ImageField(upload_to='Profesor', null=False, blank=False, verbose_name="Foto Profesor")
    areaes = models.CharField(max_length=25, null=False, verbose_name="Area:")
    sueldo = models.DecimalField(max_digits=13, decimal_places=2, null=False, verbose_name="Entre el Sueldo:")
    fechar = models.DateTimeField(auto_now_add=True)
    usuari = models.CharField(max_length=3, null=True)
    estatu = models.BooleanField(null=True)
  
class Meta:
    fields = ['codigo','nombre','direcc','areas','telere','telece','cedula','genero','sueldo','fotopr','estatu']
    ordering = ['codigo']
    
option1=[
 [1, 'Pago'],
 [2, 'Ajuste ']
 ]
class bdcobros(models.Model):
    secuen = models.CharField(max_length=9, verbose_name="Secuencia")
    factur = models.CharField(max_length=8, null=False, verbose_name="No. Factura:")
    codalu = models.CharField(max_length=9, null=False, verbose_name="Codido del Alumno:")
    montos = models.DecimalField(max_digits=13, decimal_places=2, null=False, verbose_name="Monto:")
    feccob = models.DateField(null=False, verbose_name="Fecha del Cobro:")
    concep = models.TextField(max_length=50, null=False, verbose_name="Concepto:")
    tipofa = models.IntegerField(verbose_name="Tipo de Pago")
    cajero = models.CharField(max_length=3, null=False, verbose_name="Cajero:") 
    fechar = models.DateTimeField(auto_now_add=True)
    usuari = models.CharField(max_length=3, null=True)
    estatu = models.BooleanField(null=True)
  
class Meta:
    fields = ['secuen','factur','codalu','feccob','montos','concep','tipopa','cajero','estatu']
    ordering = ['secuen']
  
option2=[
  [1, 'Factura'],
  [2, 'Ajuste ']
]
class bdfacturas(models.Model):
    secuen = models.CharField(max_length=9, verbose_name="Secuencia")
    factur = models.CharField(max_length=8, null=False, verbose_name="No. Factura:")
    codalu = models.CharField(max_length=9, null=False, verbose_name="Codido del Alumno:")
    codpro = models.CharField(max_length=3, null=False, verbose_name="Codido del Profesor:")
    montos = models.DecimalField(max_digits=13, decimal_places=2, null=False, verbose_name="Entre el Monto:")
    feccob = models.DateField(null=False, verbose_name="Fecha del Cobro:")
    concep = models.TextField(max_length=50, null=False, verbose_name="Concepto:")
    tipofa = models.IntegerField(verbose_name="Tipo de Factura")
    cajero = models.CharField(max_length=3, null=False, verbose_name="Cajero:") 
    fechar = models.DateTimeField(auto_now_add=True)
    usuari = models.CharField(max_length=3, null=True)
    estatu = models.BooleanField(null=True)
  
class Meta:
    fields = ['secuen','factur','codalu','codpro','feccob','montos','concep','tipofa','cajero','estatu']
    ordering = ['secuen']   
       
class bdaulas(models.Model):
    codaul = models.AutoField(auto_created = True, primary_key = True, verbose_name="Codigo Aula")
    nombre = models.CharField(max_length=40, null=False, verbose_name="Nombre del aula:")
    ubicac = models.CharField(max_length=30, null=False, verbose_name="Ubicacion del aula:") 
    fechar = models.DateTimeField(auto_now_add=True)
    usuari = models.CharField(max_length=3, null=True)
    estatu = models.BooleanField(null=True)

class Meta:
    fields = ['codaul','nombre','ubicac','estatu']
    ordering = ['nombre']  

     
class bdcalifica(models.Model):
    secenc = models.AutoField(auto_created = True, primary_key = True, verbose_name="Secuencia")
    codalu = models.CharField(max_length=9, null=False, verbose_name="Codido del Alumno:")
    codpro = models.CharField(max_length=3, null=False, verbose_name="Codido del Profesor:")  
    codgru = models.CharField(max_length=3, null=False, verbose_name="Codido del Grupo:")  
    codmat = models.CharField(max_length=3, null=False, verbose_name="Codido de la Materia;")  
    fecreg = models.DateField(null=False, verbose_name="Fecha del Registro:")
    notas1 = models.IntegerField(verbose_name='Calificacion 1')
    notas2 = models.IntegerField(verbose_name='Calificacion 2')
    notas3 = models.IntegerField(verbose_name='Calificacion 3')
    notas4 = models.IntegerField(verbose_name='Calificacion 4')
    notas5 = models.IntegerField(verbose_name='Calificacion 5')
    notas6 = models.IntegerField(verbose_name='Calificacion 6') 
    fechar = models.DateTimeField(auto_now_add=True)
    usuari = models.CharField(max_length=3, null=True)
    estatu = models.BooleanField(null=True)
  
class Meta:
   fields = ['secuen','codalu','codpro','codgru','codmat','fecreg','notas1','notas2','notas3','notas4','notas5','notas6','estatu']
   ordering = ['codalu'] 
          
class bdmateria(models.Model):
    codmat = models.AutoField(auto_created = True, primary_key = True, verbose_name="Codigo Materia")
    nombre = models.CharField(max_length=40, null=False, verbose_name="Nombre de la Materia:")
    credit = models.IntegerField(null=False, verbose_name="Credito:") 
    fechar = models.DateTimeField(auto_now_add=True)
    usuari = models.CharField(max_length=3, null=True)
    estatu = models.BooleanField(null=True)
  
class Meta:
    fields = ['codmat','nombre','credit','estatu']
    ordering = ['codmat']   
    
    
class bdgrupos(models.Model):
    codgru = models.AutoField(auto_created = True, primary_key = True, verbose_name="Codigo Grupo")
    nombre = models.CharField(max_length=50, null=False, verbose_name="Nombre del Grupo:")
    codpro = models.CharField(max_length=3, null=False, verbose_name="Codido del Profesor:")
    codhor = models.CharField(max_length=20, null=False, verbose_name="Horario del Grupo:")
    fecini = models.DateField(null=False, verbose_name="Fecha Inicial del Grupo:")
    fecfin = models.DateField(null=False, verbose_name="Fecha Final del Grupo:")
    mincan = models.IntegerField(verbose_name="Cantidad de Estudiante Minima del grupo")
    condic = models.BooleanField(verbose_name="Condicion del grupo")
    fechar = models.DateTimeField(auto_now_add=True)
    usuari = models.CharField(max_length=3, null=True)
    estatu = models.BooleanField(null=True)
 
class Meta:
   fields = ['codgru','nombre','codpro','codhor','fecini','fecfin','mincan','condic','estatu']
   ordering = ['codgru']       
 

class bdhorario(models.Model):
    codhor = models.AutoField(auto_created = True, primary_key = True, verbose_name="Codigo Horario")
    nombre = models.CharField(max_length=50, null=False, verbose_name="Nombre del Horario:")
    fechar = models.DateTimeField(auto_now_add=True)
    usuari = models.CharField(max_length=3, null=True)
    estatu = models.BooleanField(null=True)
  
class Meta:
  fields = ['codhor','nombre','estatu']
  ordering = ['codhor']   
         
class bdcurso(models.Model):
    codcur = models.AutoField(auto_created = True, primary_key = True, verbose_name="Codigo Curso")
    nombre = models.CharField(max_length=50, null=False, verbose_name="Nombre del Curso:")
    facult = models.CharField(max_length=50, null=False, verbose_name="Facultad:")
    fechar = models.DateTimeField(auto_now_add=True)
    usuari = models.CharField(max_length=3, null=True)
    estatu = models.BooleanField(null=True)

class Meta:
  fields = ['codcur','nombre','facult','estatu']
  ordering = ['codcur']   
    
class bdcierre(models.Model):
    findia = models.DateField(null=False, verbose_name="Fecha del Fin de Dia:")
    fechar = models.DateTimeField(auto_now_add=True)
    usuari = models.CharField(max_length=3, null=True)
    estatu = models.BooleanField(null=True)

class Meta:
   fields = ['findia']
    
class bdhistfact(models.Model):
    secuen = models.CharField(max_length=9, verbose_name="Secuencia")
    factur = models.CharField(max_length=8, null=False, verbose_name="No.Factura:")
    codalu = models.CharField(max_length=9, null=False, verbose_name="Codido del Alumno:")
    codpro = models.CharField(max_length=3, null=False, verbose_name="Codido del Profesor:")
    montos = models.DecimalField(max_digits=13, decimal_places=2, null=False, verbose_name="Monto:")
    feccob = models.DateField(null=False, verbose_name="Fecha del Cobro:")
    concep = models.TextField(max_length=50, null=False, verbose_name="Concepto:")
    tipofa = models.CharField(max_length=1, null=False, verbose_name="Tipo de Cobro:") 
    cajero = models.CharField(max_length=3, null=False, verbose_name="Cajero:") 
    fechar = models.DateTimeField(auto_now_add=True)
    usuari = models.CharField(max_length=3, null=True)
    estatu = models.BooleanField(null=True)
  
class Meta:
   fields = ['secuen','factur','codalu','codpro','feccob','montos','concep','tipofa','cajero','estatu']
    
class bdhistcobr(models.Model):
    secuen = models.CharField(max_length=9, verbose_name="Secuencia")
    factur = models.CharField(max_length=8, null=False, verbose_name="No. Factura:")
    codalu = models.CharField(max_length=9, null=False, verbose_name="Codido del Alumno:")
    montos = models.DecimalField(max_digits=13, decimal_places=2, null=False, verbose_name="Monto:")
    feccob = models.DateField(null=False, verbose_name="Fecha del Cobro:")
    concep = models.TextField(max_length=50, null=False, verbose_name="Concepto:")
    tipopa = models.CharField(max_length=1, null=False, verbose_name="Tipo de Cobro:")
    cajero = models.CharField(max_length=3, null=False, verbose_name="Cajero:") 
    fechar = models.DateTimeField(auto_now_add=True)
    usuari = models.CharField(max_length=3, null=True)
    estatu = models.BooleanField(null=True)
  
class Meta:
  fields = ['secuen','factur','codalu','feccob','montos','concep','tipopa','cajero','estatu']
       
class bdtandas(models.Model):
    codtan = models.AutoField(auto_created = True, primary_key = True, verbose_name="Codigo Tanda")
    nombre = models.CharField(max_length=50, null=False, verbose_name="Nombre de la Tanda:")
    fechar = models.DateTimeField(auto_now_add=True)
    usuari = models.CharField(max_length=3, null=True)
    estatu = models.BooleanField(null=True)

class Meta:
  fields = ['codtan','nombre','estatu']
  ordering = ['codtan']   
    
class bdsecuencia(models.Model):
    estudi = models.IntegerField(null=False, blank=False)
    profes = models.IntegerField(null=False, blank=False)
    factur = models.IntegerField(null=False, blank=False)
    cobros = models.IntegerField(null=False, blank=False)
    aulass = models.IntegerField(null=False, blank=False)
    grupos = models.IntegerField(null=False, blank=False)
    materi = models.IntegerField(null=False, blank=False)
    horari = models.IntegerField(null=False, blank=False)
    tandas = models.IntegerField(null=False, blank=False)
    cursos = models.IntegerField(null=False, blank=False)
    inscri = models.IntegerField(null=False, blank=False)
    salida = models.IntegerField(null=False, blank=False)
    transa = models.IntegerField(null=False, blank=False)
    cajero = models.IntegerField(null=False, blank=False)
    estatu = models.BooleanField(null=False, blank=False)
  
class Meta:
    fields = ['estudi','profes','factur','cobros','aulass','grupos','materi','horari','tandas','cursos','inscri','salida','transa','cajero']
      
class bdinscripcio(models.Model):
    factur = models.CharField(max_length=8, null=False, verbose_name="No. Factura:")
    codalu = models.CharField(max_length=9, null=False, verbose_name="Codido Alumno:")
    codpro = models.CharField(max_length=3, null=False, verbose_name="Codido Profesor:")
    codgru = models.CharField(max_length=3, null=False, verbose_name="Codido Grupo:")  
    codmat = models.CharField(max_length=3, null=False, verbose_name="Codido Materia:")  
    codhor = models.CharField(max_length=3, null=False, verbose_name="Codido Horario:") 
    montos = models.DecimalField(max_digits=13, decimal_places=2, null=False, verbose_name="Monto:")
    feccob = models.DateField(null=False, verbose_name="Fecha Cobro:")
    concep = models.TextField(max_length=50, null=False, verbose_name="Concepto:")
    tipofa = models.TextField(max_length=1, verbose_name="Tipo de Factura") 
    cajero = models.CharField(max_length=3, null=False, verbose_name="Cajero:") 
    fechar = models.DateTimeField(auto_now_add=True)
    usuari = models.CharField(max_length=3, null=True)
    estatu = models.BooleanField(null=True)
  
class Meta:
    fields = ['secuen','factur','codalu','codpro','codgru','codmat','codhor','montos','concep','tipofa','cajero','estatu']
    ordering = ['secuen']       
    
class bdsalida(models.Model):
    numsal = models.AutoField(auto_created = True, primary_key = True, verbose_name="No. Salida")
    concep = models.CharField(max_length=50, null=False, verbose_name="Concepto:")
    montos = models.DecimalField(max_digits=13, decimal_places=2, null=False, verbose_name="Monto:")
    fecsal = models.DateField(null=False, verbose_name="Fecha de la Salida:") 
    cuenta = models.CharField(max_length=6, null=False, verbose_name="Cuenta:")
    cajero = models.CharField(max_length=3, null=False, verbose_name="Cajero:") 
    fechar = models.DateTimeField(auto_now_add=True)
    usuari = models.CharField(max_length=3, null=True)
    estatu = models.BooleanField(null=True)

class Meta:
   fields = ['salnum','concep','moontos','fecsal','cuenta','cajero']
   ordering = ['secuen']       
    
class bdcajero(models.Model):
    codcaj = models.AutoField(auto_created = True, primary_key = True, verbose_name="Codigo Cajero")
    nombre = models.CharField(max_length=40, null=False, verbose_name="Nombre Materia:")
    nivelc = models.CharField(max_length=1, null=False, verbose_name="Nivel Acceso:")
    feccre = models.DateField(null=False, verbose_name="Fecha Registro:")
    fechar = models.DateTimeField(auto_now_add=True)
    usuari = models.CharField(max_length=3, null=True)
    estatu = models.BooleanField(null=True)
  
class meta:  
    fields = ['codccaj','nombre','nivelc','feccre','estatu']
    ordering = ['codcaj']   
    
class bdempresa(models.Model):
    codemp = models.AutoField(auto_created = True, primary_key = True, verbose_name="Codigo Empresa")
    nombre = models.CharField(max_length=100, null=False, verbose_name="Nombre:")
    direcc = models.CharField(max_length=100, null=False, verbose_name="Direccion:")
    dire02 = models.CharField(max_length=100, null=False, verbose_name="Direccion:")
    telefo = models.CharField(max_length=13, null=False, verbose_name="No. Telefono:")
    tele02 = models.CharField(max_length=13, null=False, verbose_name="No. Telefono:")
    correo = models.EmailField("Coreo electronico", null=False)
    RegRNC = models.CharField(max_length=13, null=False, verbose_name="RNC.:")
    nivelc = models.IntegerField(null=False, verbose_name="Nivel acceso:")
    feccre = models.DateField(null=False, verbose_name="Fecha del Registro:")
    fechar = models.DateTimeField(auto_now_add=True)
    usuari = models.CharField(max_length=3, null=True)
    estatu = models.BooleanField(null=True)
  
class Meta:
    fields = ['codemp','nombre','direcc','dire02','telefo','tele02','correo','regRNC','nivelc','feccre','estatu']
    ordering = ['codemp']    