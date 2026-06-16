from django.urls import path
from . import views


urlpatterns = [
    
        path("", views.homme_page_view, name= 'home'),
        path("contact/", views.contact_view,  name = "contact")

        
]
