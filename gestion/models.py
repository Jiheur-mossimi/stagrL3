from django.db import models

# Create your models here.

class Categorie (models.Model):
    code = models.CharField(max_length=10, null=True, verbose_name="Code de la catégorie")
    nom = models.CharField(max_length=100, verbose_name="Nom de la catégorie", null=True)

    def __str__(self):
        return self.nom
    
class Produit (models.Model):
    code = models.CharField(max_length=10, null=True, verbose_name="code du département")
    libelle = models.CharField(max_length=100, verbose_name="libelle du département", null=True)
    prix = models.FloatField(verbose_name="prix du produit", null=True)
    categorie = models.ForeignKey(Categorie, on_delete=models.CASCADE, null=True)