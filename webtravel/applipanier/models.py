from django.db import models
from django.contrib.auth.models import User
from applitravel.models import Voyage

# Create your models here.

class Commande(models.Model):
    # IDCommande est une clé primaire auto-incrémentée
    IDCommande = models.AutoField(primary_key=True)
    
    # Date de la commande
    DateCommande = models.DateField()
    
    # Etat du paiement de la commande
    Payee = models.BooleanField()
    
    # Le prix est décimal, maximum 8 chiffres dont 2 décimales
    Prix = models.DecimalField(max_digits=8, decimal_places=2)
    
    # ID utilisateur qui est une clé étrangère de la classe User
    User_ID = models.ForeignKey(
        User,
        on_delete=models.DO_NOTHING,
        null=True,
        related_name="user_id"
    )
    
    # Une méthode de type 'tostring'
    def __str__(self):
        return str(self.IDCommande)


class LigneCommande(models.Model):
    # IDLigneCommande est une clé primaire auto-incrémentée
    IDLigneCommande = models.AutoField(primary_key=True)
    
    # Quantité
    Quantite = models.IntegerField()
    
    # Le prix est décimal, maximum 8 chiffres dont 2 décimales
    Prix = models.DecimalField(max_digits=8, decimal_places=2)
    
    # Commande_ID
    Commande_ID = models.ForeignKey(
        Commande,
        on_delete=models.CASCADE,
        related_name="ID_Commande"
    )
    
    # Voyage_ID
    Voyage_ID = models.ForeignKey(
        Voyage,
        on_delete=models.DO_NOTHING,
        related_name="ID_Voyage"
    )
    
    # Une méthode de type 'tostring'
    def __str__(self):
        return str(self.IDLigneCommande)
