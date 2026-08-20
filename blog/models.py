from django.db import models

# Create your models here.

class Sertifikat(models.Model):
    img = models.ImageField(("Sertifikat"), upload_to='media/img/')
    pdf = models.FileField(("PDF ni kiriting:") , upload_to='media/pdf')
    date = models.DateTimeField( auto_now_add=True)
    
    