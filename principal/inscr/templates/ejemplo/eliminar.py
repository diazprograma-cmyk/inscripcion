def eliminarecord():
   estudiantes = bdestudiant.objects.get(patente=id) 
   
   estudiantes.delete()

   return redirec(to="home")