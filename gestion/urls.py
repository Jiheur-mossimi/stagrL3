from django.urls import path
from .views import *

urlpatterns = [
            # login
    path('', connexion, name='connexion'),
            # register
    path('inscription/', inscription, name='inscription'),
            # home
    path('home/', home, name='home'),
            # - Pages pour créer
    path('categorie/add', categorie_views, name="categorie"),
    path('produit/add', produit_views, name="produit"),

                # Pages pour modifier
    path('mcategorie/<str:cat>/', mcategorie_views, name="mcategorie"),
    path('mproduit/<str:pro>/', mproduit_views, name="mproduit"),
    
                #Pages pour les listes
    path('categories/', categories_views, name="categories"),
    path('produits/', produits_views, name="produits"),

                    #-----------------------

    # 2 Les actions des pages
                # Pour enrégistrer nouvelle
    path('ecategorie/', ecategorie_views, name="ecategorie"),
    path('eproduit/', eproduit_views, name="eproduit"),
    
                # pour modifier un élément
    path('emcategorie/', emcategorie_views, name="emcategorie"),
    path('emproduit/', emproduit_views, name="emproduit"),

                # Pour Supprimer
    path('scategorie/<str:cat>/', scategorie_view, name="scategorie"),
    path('sproduit/<str:pro>/', sproduit_view, name="sproduit"),

]
