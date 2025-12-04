from django.urls import path
from .views import Registratsiya

urlpatterns = [
    path("registratsiya/", Registratsiya.as_view(), name="registratsiya")
]
