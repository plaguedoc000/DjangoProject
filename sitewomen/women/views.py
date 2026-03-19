from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    return HttpResponse("Welcome to Women Women Women")

def categories(request):
    return HttpResponse("<h1>Статьи по категориям</h1>")