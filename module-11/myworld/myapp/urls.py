#Mariana Baker
#11.2 Assignment

from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
]