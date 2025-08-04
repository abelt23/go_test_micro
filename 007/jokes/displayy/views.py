"""from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def disp(request):
  return httpresponse("hello")"""
from django.shortcuts import render
from django.http import HttpResponse
import pyjokes

# Create your views here.
def joke1(request):
 jokes = [pyjokes.get_joke() for _ in range(4)]
 jokes_html = '<br>'.join(jokes)
 return render(request, 'jokes.html', {'jokes': jokes_html})

def velcomen(request):
    return HttpResponse("VElcomen")


