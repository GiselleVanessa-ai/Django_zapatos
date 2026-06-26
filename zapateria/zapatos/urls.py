from django.urls import path
from . import views

urlpatterns = [
    path("", views.lista_zapatos, name="lista_zapatos"),
]

