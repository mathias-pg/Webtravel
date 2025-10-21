from django.shortcuts import render
from applicompte.models import TravelUser
from applipanier.models import Commande, LigneCommande
from django.contrib.auth.models import User

from datetime import timedelta, datetime
from django.utils.timezone import make_aware
import json

# Create your views here.

def revenus(request):
    # Pour récupérer l'utilisateur courant
    user = None
    if request.user.is_authenticated:
        user = TravelUser.objects.get(id = request.user.id)
    
    # Date actuelle
    end_date = make_aware(datetime.now())
    
    # Date il y a 7 jours
    start_date = end_date - timedelta(days=7)
    
    # Bon execute la requête
    lesCommandesPayees = Commande.objects.all().filter(Payee = True).filter(DateCommande__range=(start_date, end_date)).order_by('DateCommande')
    
    # Je crée les 2 listes vides qui seront utilisées
    # par le script js via les variables de gabarits
    lesDatesDesCommande = []
    lesMontantsDesCommandes = []
    
    for commande in lesCommandesPayees:
        laDate = commande.DateCommande.strftime('%d/%m/%Y')
        leMontant = float(commande.Prix)
        if laDate not in lesDatesDesCommande:
            lesDatesDesCommande.append(laDate)
            lesMontantsDesCommandes.append(leMontant)
        else:
            i = lesDatesDesCommande.index(laDate)
            lesMontantsDesCommandes[i] += leMontant
    
    return render(
        request,
        'applistats/revenus.html',
        {
            'dates': lesDatesDesCommande,
            'montants': lesMontantsDesCommandes,
            'user': user
        }
    )





def ventes(request):
    # Non récupère l'utilisateur courant
    user = None
    if request.user.is_authenticated :
        user = TravelUser.objects.get(id = request.user.id)
   
    # Date actuelle
    end_date = make_aware(datetime.now())
   
    # Date il y a 7 jours
    start_date = end_date - timedelta(days=7)
   
    # Non execute la requête
    lesCommandePayees = Commande.objects.all().filter(Payee = True).filter(DateCommande__range=(start_date, end_date)).order_by('DateCommande')
   
    # Initialisation des variables qui servent utilisées
    # par le script js via des variables de gabarits
    nomdeVoyages = []
    venteDesVoyages = []

    for commande in lesCommandePayees :
        leslignesPourCetteCommande = LigneCommande.objects.filter(Commande_ID=commande.IDCommande)
        for item in leslignesPourCetteCommande :
            nomVoyage = item.Voyage_ID.Titre
            qte = item.Quantite
            if nomVoyage not in nomdeVoyages:
                nomdeVoyages.append(nomVoyage)
                venteDesVoyages.append(qte)
            else :
                n = nomdeVoyages.index(nomVoyage)
                venteDesVoyages[n] += qte
   
    return render(
        request,
        'applistats/ventes.html',
        {
            'nomdeVoyages' : nomdeVoyages, 
            'ventes' : venteDesVoyages,
            'user' : user
        }
    )