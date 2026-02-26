
from django.http import HttpResponse, request
from django.shortcuts import render

from application.models import Dht11

# Create your views here.
def home(request):
    return HttpResponse('bonjour à tous')

def vue(request):
    tab = Dht11.objects.all()
    s = {'tab': tab}
    return render(request, 'app.html', s)
