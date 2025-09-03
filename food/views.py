from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def biriyani(request):
    return HttpResponse('<h1><marquee>done biriyani</marquee></h1>')
def kabab(request):
    return HttpResponse('<h1><marquee>spacial kabab</marquee></h1>')
def pizza(request):
    return HttpResponse('<h1><marquee>tasty pizza</marquee></h1>')
def chips(request):
    return HttpResponse('<h1><marquee>yummy chips</marquee></h1>')
