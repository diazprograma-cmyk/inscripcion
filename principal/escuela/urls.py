"""
URL configuration for escuela project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
#from inscr.views import ProfesorList

from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('inscr.urls')),
    path('alumnos/', include('inscr.urls')),
    path('estudiantes/', include('inscr.urls')), 
    path('Profesores/', include('inscr.urls')), 
    path('grupos/', include('inscr.urls')),
    path('curso/', include('inscr.urls')),
    path('materia/', include('inscr.urls')),
    path('aulas/', include('inscr.urls')),
    path('horario/', include('inscr.urls')),
    #-------------------------------------
    path('menu03/', include('inscr.urls')),
    path('consestud/', include('inscr.urls')),
    path('consprof/', include('inscr.urls')),
    path('consgrupo/', include('inscr.urls')),
    path('conscurso/', include('inscr.urls')),
    path('consmater/', include('inscr.urls')),
    path('consulas/', include('inscr.urls')),
    path('constandas/', include('inscr.urls')),
    path('conshorar/', include('inscr.urls')),
    #---------------------------------------
    path('editaprof/', include('inscr.urls')),
    path('editagrupo/', include('inscr.urls')),
    path('editacurso/', include('inscr.urls')),
    path('editamater/', include('inscr.urls')),
    path('editaulas/', include('inscr.urls')),
    path('editatandas/', include('inscr.urls')),
    path('editahorar/', include('inscr.urls')),
]
urlpatterns+= static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)