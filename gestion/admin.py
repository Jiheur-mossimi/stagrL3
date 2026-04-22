from django.contrib import admin
from .models import Categorie, Produit
# Register your models here.

admin.site.register(Categorie, list_display=['code', 'nom'])
admin.site.register(Produit, list_display=['code', 'libelle', 'prix', 'categorie'])