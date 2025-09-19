from django.http import HttpResponse

# def home_view(request):
#     return HttpResponse("<h1>Welcome to the Homepage!</h1>")

from django.shortcuts import render

def home_view(request):
    return render(request, 'home.html')