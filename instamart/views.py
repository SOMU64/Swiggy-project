from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def chips(request):
    return HttpResponse('<h1><marquee>lays</marquee></h1>')
def dairymilk(request):
    return HttpResponse('<h1><marquee>cadbury choclate</marquee></h1>')