from django.shortcuts import render
from .models import *
# Create your views here.

def index(request):
    sertifikatlar = Sertifikat.objects.order_by("-date")
    return render(request , 'blog/index.html', {'sertifikatlar': sertifikatlar})