from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from .form import CustomUserCreationForm
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import *
# Create your views here.

        # Function___ :
        
        # inscription_.
def inscription(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('connexion.html')
    else:
        form = CustomUserCreationForm()
    return render(request, 'gestion/inscription.html', {'form': form})

        # Connexion_.
def connexion(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else :
            messages.error(request, 'Nom d\'utilisateur ou mot de passe incorrect')
    return render(request, 'gestion/connexion.html')

        #_______  _________  _______  _____  ____
        
        
        # The Pages 
        # __home___.
def home(request):
    ncategorie = Categorie.objects.count()
    nproduit = Produit.objects.count()
    ctx = {
        'ncategorie' : ncategorie,
        'nproduit' : nproduit,
        'title' : "Home"
    }
    return render(request, 'gestion/home.html', ctx)

        # Page de création___
        # __ For Category__
    
def categorie_views(requete):
    ctx = {
        'title' : "Formulaire Catégorie"
    }
    return render(requete, 'gestion/categorie.html', ctx)
        # __ For Product__
        
def produit_views(requete):
    categories = Categorie.objects.all()
    ctx = {
        'title' : "Formulaire Produit",
        'categories' : categories
    }
    return render(requete, 'gestion/produit.html', ctx)

        # Page for list
        # __ Category __
        
def categories_views(requete):
    categories = Categorie.objects.all()
    ctx = {
        'categories' : categories,
        'title' : "Gestion des Catégories"
    }
    return render(requete, 'gestion/categories.html', ctx)

        # __ For Product__
def produits_views(requete):
    produits = Produit.objects.all()
    ctx = {
        'produits' : produits,
        'title' : "Gestion des produits"
    }
    return render(requete, 'gestion/produits.html', ctx)
 #___  ____  ____  _____  _______  _____  ____
 
        # Page for modification
        # __ For Category__
def mcategorie_views(requete, cat):
    mcat = Categorie.objects.get(code=cat)
    ctx ={
        'c': mcat,
        'title': "Modification d'une Catégorie",
    }
    return render(requete,'gestion/mcategorie.html', ctx)

        # __ For Product__
def mproduit_views(requete, pro):
    mpro = Produit.objects.get(code=pro)
    categories = Categorie.objects.all()
    
    ctx = {
        'p' : mpro,
        'categories' : categories,
        'title': "Modification d'un Produit"
    }
    return render(requete, 'gestion/mproduit.html', ctx)
    #___  ____  ____  _____  ___  ____  _____  ____
    
        # __[Function for pages]__
        
        # __Function for Delete
def scategorie_view(requete, cat):
    c_s = Categorie.objects.get(code=cat)
    c_s.delete()
    categories = Categorie.objects.all()
    ctx = {
        'categories' : categories,
        'title' : "Gestion des Catégories"
    }
    return render(requete, 'gestion/categories.html', ctx)

        # __Function for Delete_
        
def sproduit_view(requete, pro):
    p_s = Produit.objects.get(code=pro)
    p_s.delete()
    produits = Produit.objects.all()
    ctx = {
        'produits' : produits,
        'title' : "Gestion des Produits"
    }
    return render(requete, 'gestion/produits.html', ctx)
    #___  ____  ____  _____  ___  ____  _____  ____
    
        # ___Function Save__&
        
        # --- if Category and Product is news ---

def ecategorie_views(requete):
    co = requete.POST['code']
    no = requete.POST['nom']
    ecat = Categorie.objects.filter(code=co)

    new = Categorie()
    new.code = co
    new.nom = no
    new.save()

    categories = Categorie.objects.all()
    ctx = {
        'categories' : categories,
        'title' : "Gestion des Catégories"
    }
    return render(requete, 'gestion/categories.html', ctx)
        #  __ ___ ___ ___ ___ ___ ___ 
        
def eproduit_views(requete):
    co = requete.POST['code']
    li = requete.POST['libelle']
    pr = requete.POST['prix']

    cat_code = requete.POST['categorie'] 
    cat = Categorie.objects.get(code=cat_code)
    epro = Produit.objects.filter(code=co)

    new = Produit()
    new.code = co
    new.libelle = li 
    new.prix = pr
    new.categorie = cat
    new.save()

    produits = Produit.objects.all()
    ctx = {
        'produits' : produits,
        'title' : "Gestion des Produits"
    }
    return render(requete, 'gestion/produits.html', ctx)

         # --- if Category and Product exist ---

def emcategorie_views(requete):
    co = requete.POST['code']
    no = requete.POST['nom']
    emc = Categorie.objects.filter(code=co)

    hold = emc.first()
    hold.nom = no
    hold.save()

    categories = Categorie.objects.all()
    ctx = {
        'categories' : categories,
        'title' : "Gestion des Categories"
    }
    return render(requete,'gestion/categories.html', ctx)
        #  __ ___ ___ ___ ___ ___ ___ 
        
def emproduit_views(requete):
    co = requete.POST['code']
    li = requete.POST['libelle']
    pr = requete.POST['prix']

    cat_code = requete.POST['categorie'] 
    cat = Categorie.objects.get(code=cat_code)

    emp = Produit.objects.filter(code=co)

    hold = emp.first()
    hold.libelle = li
    hold.prix = pr
    hold.categorie = cat
    hold.save()

    produits = Produit.objects.all()
    ctx = {
        'produits' : produits,
        'title' : "Gestion des Produits"
    }
    return render(requete, 'gestion/produits.html', ctx)
