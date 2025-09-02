from django.db import models

# Create your models here.

class Ville(models.Model) :
    IDVille = models.AutoField(primary_key = True)

    NomVille = models.CharField(max_length = 50)

    NomPays = models.CharField(max_length = 50)

    def __str__(self) -> str :
        return self.NomVille + ' ('+ self.NomPays + ')'


class Voyage(models.Model) :
    IDVoyage = models.AutoField(primary_key = True)

    Titre = models.CharField(max_length = 50)

    Prix = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self) -> str :
        return self.Titre + ' ('+ self.Prix + '€)'