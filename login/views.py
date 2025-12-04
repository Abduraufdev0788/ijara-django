from django.shortcuts import render
from django.http import HttpRequest, HttpResponse, JsonResponse
from django.views import View

class Registratsiya(View):
    def get(self, request:HttpRequest)->HttpResponse:
        return render(request=request, template_name="registratsiya.html")