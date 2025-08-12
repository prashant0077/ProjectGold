from django.urls import path
from.views import home, about , foot, contact, project, Contact_form, Project_form,sucess
from django.conf.urls.static import static
from django.conf import settings


urlpatterns = [

    path('',home, name="home"),
    path('about/',about, name = "about"),
    path('foot/',foot, name = "foot"),
    path('contact/',contact, name = "contact"),
    path('project/',project, name = "project"),
    path('contact_form/',Contact_form, name = "contact_form"),
    path('Project_form/',Project_form, name = "Project_form"),
    path('sucess/',sucess, name = "sucess"),


    
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

   







