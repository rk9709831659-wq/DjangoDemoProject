from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    un = "XYZ"

    cc = {
        'name': un,
        'age': 18,
    }

    return render(request, "index.html", cc)