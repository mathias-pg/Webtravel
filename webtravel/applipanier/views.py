from django.shortcuts import render
from django.contrib.auth.models import User
from applipanier.models import Commande, LigneCommande
from applitravel.models import Voyage
from datetime import date

# Create your views here.

def afficherPanier(request):
    # On récupère l'utilisateur
    user = None
    if request.user.is_authenticated:
        user = User.objects.get(id=request.user.id)
    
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
                'lesLignesDuPanier': DetailPanier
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