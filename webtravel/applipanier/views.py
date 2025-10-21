from django.shortcuts import render
from django.contrib.auth.models import User
from applipanier.models import Commande, LigneCommande
from applitravel.models import Voyage
from datetime import date
from applicompte.models import TravelUser

# Create your views here.

def afficherPanier(request):
    # On récupère l'utilisateur
    user = None
    if request.user.is_authenticated:
        user = TravelUser.objects.get(id = request.user.id)
    
    # On récupère les commandes non payées
    lesCommandesNonPayees = Commande.objects.filter(User_ID=user).filter(Payee=False)
    
    # Si le panier n'est pas vide
    if lesCommandesNonPayees.exists():
        # On construit le panier à partir des lignes de la commande
        panier = lesCommandesNonPayees[0]
        lesLignesDuPanier = LigneCommande.objects.filter(Commande_ID=panier.IDCommande)
        
        # On construit le panier en ajoutant le calcul du total par ligne
        DetailPanier = []
        for pan in lesLignesDuPanier:
            DetailPanier.append({
                'Titre': pan.Voyage_ID.Titre,
                'Total': pan.Prix * pan.Quantite,
                'Prix': pan.Prix,
                'Quantite': pan.Quantite,
                'IDVoyage': pan.Voyage_ID.IDVoyage
            })
        
        return render(
            request,
            'applipanier/panier.html',
            {
                'user': user, 
                'panier': panier, 
                'lesLignesDuPanier': DetailPanier,
                'current_page' : 'panier'
            }
        )
    
    else:
        lesVoyages = Voyage.objects.all()
        
        return render(
            request,
            'applitravel/voyages.html',
            {
                'voyages': lesVoyages, 
                'user': user
            }
        )
    





def ajouterVoyageAuPanier(request, IDVoyage):
    user = None
    if request.user.is_authenticated:
        user = TravelUser.objects.get(id=request.user.id)
    
    voyage = Voyage.objects.get(IDVoyage=IDVoyage)
    
    lesCommandesNonPayees = Commande.objects.filter(User_ID=user).filter(Payee=False)
    
    if lesCommandesNonPayees.exists():
        panier = lesCommandesNonPayees[0]
    else:
        panier = Commande()
        panier.DateCommande = date.today()
        panier.Payee = False
        panier.Prix = 0
        panier.User_ID = user
        panier.save()
    
    panier.Prix += voyage.Prix
    panier.save()
    
    lesLignesDuPanier = LigneCommande.objects.filter(Commande_ID=panier.IDCommande)
    ligneVoyage = lesLignesDuPanier.filter(Voyage_ID=voyage)
    
    if ligneVoyage.exists():
        ligne = ligneVoyage[0]
        ligne.Quantite += 1
        ligne.save()
    else:
        ligne = LigneCommande()
        ligne.Voyage_ID = voyage
        ligne.Quantite = 1
        ligne.Prix = voyage.Prix
        ligne.Commande_ID = panier
        ligne.save()
    
    lesLignesDuPanier = LigneCommande.objects.filter(Commande_ID=panier.IDCommande)
    
    DetailPanier = []
    for pan in lesLignesDuPanier:
        DetailPanier.append({
            'Titre': pan.Voyage_ID.Titre,
            'Total': pan.Prix * pan.Quantite,
            'Prix': pan.Prix,
            'Quantite': pan.Quantite,
            'IDVoyage': pan.Voyage_ID.IDVoyage
        })
    
    return render(
        request,
        'applipanier/panier.html',
        {
            'user': user,
            'panier': panier,
            'lesLignesDuPanier': DetailPanier,
            'current_page': 'panier'
        }
    )


def retirerDuPanier(request, IDVoyage):
    user = None
    if request.user.is_authenticated:
        user = TravelUser.objects.get(id=request.user.id)
    
    lesCommandesNonPayees = Commande.objects.filter(User_ID=user).filter(Payee=False)
    panier = lesCommandesNonPayees[0]
    
    voyage = Voyage.objects.get(IDVoyage=IDVoyage)
    
    ligne = LigneCommande.objects.filter(Commande_ID=panier, Voyage_ID=voyage)[0]
    
    quantite = ligne.Quantite
    
    ligne.delete()
    
    panier.Prix -= (quantite * voyage.Prix)
    
    panier.save()
    
    lesLignesDuPanier = LigneCommande.objects.filter(Commande_ID=panier.IDCommande)
    
    if not lesLignesDuPanier.exists():
        panier.delete()
        panier = None
        lesLignesDuPanier = None
        DetailPanier = None
    else:
        DetailPanier = []
        for pan in lesLignesDuPanier:
            DetailPanier.append({
                'Titre': pan.Voyage_ID.Titre,
                'Total': pan.Prix * pan.Quantite,
                'Prix': pan.Prix,
                'Quantite': pan.Quantite,
                'IDVoyage': pan.Voyage_ID.IDVoyage
            })
    
    return render(
        request,
        'applipanier/panier.html',
        {
            'user': user,
            'panier': panier,
            'lesLignesDuPanier': DetailPanier,
            'current_page': 'panier'
        }
    )


def viderPanier(request):
    user = None
    if request.user.is_authenticated:
        user = TravelUser.objects.get(id=request.user.id)
    
    lesCommandesNonPayees = Commande.objects.filter(User_ID=user).filter(Payee=False)
    
    if lesCommandesNonPayees.exists():
        panier = lesCommandesNonPayees[0]
        panier.delete()
    
    panier = None
    lesLignesDuPanier = None
    
    return render(
        request,
        'applipanier/panier.html',
        {
            'user': user,
            'panier': panier,
            'lesLignesDuPanier': lesLignesDuPanier,
            'current_page': 'panier'
        }
    )


def retirerUnVoyageDuPanier(request, IDVoyage):
    user = None
    if request.user.is_authenticated:
        user = TravelUser.objects.get(id=request.user.id)
    
    lesCommandesNonPayees = Commande.objects.filter(User_ID=user).filter(Payee=False)
    panier = lesCommandesNonPayees[0]
    
    voyage = Voyage.objects.get(IDVoyage=IDVoyage)
    
    ligne = LigneCommande.objects.filter(Commande_ID=panier, Voyage_ID=voyage)[0]
    
    quantite = ligne.Quantite
    
    panier.Prix -= voyage.Prix
    
    panier.save()
    
    if quantite == 1:
        ligne.delete()
    else:
        ligne.Quantite -= 1
        ligne.save()
    
    lesLignesDuPanier = LigneCommande.objects.filter(Commande_ID=panier.IDCommande)
    
    if not lesLignesDuPanier.exists():
        panier.delete()
        panier = None
        lesLignesDuPanier = None
        DetailPanier = None
    else:
        DetailPanier = []
        for pan in lesLignesDuPanier:
            DetailPanier.append({
                'Titre': pan.Voyage_ID.Titre,
                'Total': pan.Prix * pan.Quantite,
                'Prix': pan.Prix,
                'Quantite': pan.Quantite,
                'IDVoyage': pan.Voyage_ID.IDVoyage
            })
    
    return render(
        request,
        'applipanier/panier.html',
        {
            'user': user,
            'panier': panier,
            'lesLignesDuPanier': DetailPanier,
            'current_page': 'panier'
        }
    )


def payerPanier(request):
    user = None
    if request.user.is_authenticated:
        user = TravelUser.objects.get(id=request.user.id)
    
    lesCommandesNonPayees = Commande.objects.filter(User_ID=user).filter(Payee=False)
    panier = lesCommandesNonPayees[0]
    
    panier.Payee = True
    
    panier.save()
    
    return render(
        request,
        'applipanier/avisPaiement.html',
        {
            'user': user,
            'panier': panier
        }
    )




def clients(request):
    user = None

    if request.user.is_staff:
        lesClients = TravelUser.objects.filter(is_staff = False).order_by('date_joined')
        user = TravelUser.objects.get(id = request.user.id)
    
        return render(
            request,
            'applipanier/clients.html',
            {
                'lesClients' : lesClients,
                'user': user
            }
        )
    
    elif request.user.is_authenticated:
        lesVoyages = Voyage.objects.all()
        user = TravelUser.objects.get(id = request.user.id)
        return render(
            request,
            'applitravel/voyages.html',
            {
                'voyages': lesVoyages, 
                'user': user,
                'current_page':'voyages'
            },
        )
    
    else:
        return render(
            request,
            'applicompte/login.html',
        )


def historiqueToutesCommandes(request):
    user = None

    if request.user.is_staff:
        lesCommandePayees = Commande.objects.all().filter(Payee = True).order_by('DateCommande')
        user = TravelUser.objects.get(id = request.user.id)
    
        return render(
            request,
            'applipanier/historiqueToutesCommandes.html',
            {
                'lesCommandes' : lesCommandePayees,
                'user': user
            }
        )
    
    elif request.user.is_authenticated:
        lesVoyages = Voyage.objects.all()
        user = TravelUser.objects.get(id = request.user.id)
        return render(
            request,
            'applitravel/voyages.html',
            {
                'voyages': lesVoyages, 
                'user': user,
                'current_page':'voyages'
            },
        )
    
    else:
        return render(
            request,
            'applicompte/login.html',
        )


def historiqueCommandesClient(request, User_ID):
    user = None

    if request.user.is_staff:
        lesCommandes = Commande.objects.all().filter(Payee = True, User_ID =  User_ID).order_by('DateCommande')
        user = TravelUser.objects.get(id = request.user.id)
    
        return render(
            request,
            'applipanier/historiqueToutesCommandes.html',
            {
                'lesCommandes' : lesCommandes,
                'user': user
            }
        )
    
    elif request.user.is_authenticated:
        lesVoyages = Voyage.objects.all()
        user = TravelUser.objects.get(id = request.user.id)
        return render(
            request,
            'applitravel/voyages.html',
            {
                'voyages': lesVoyages, 
                'user': user,
                'current_page':'voyages'
            },
        )
    
    else:
        return render(
            request,
            'applicompte/login.html',
        )