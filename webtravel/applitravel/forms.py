from django import forms
from django.forms import ModelForm
from applitravel.models import Ville
from applitravel.models import Voyage
from applitravel.models import Etape

class VilleForm(forms.ModelForm):
    class Meta:
        model = Ville
        fields = ['NomVille', 'NomPays']
        labels = {
            'NomVille' : 'Nom de la ville', 
            'NomPays' : 'Nom du pays',
        }
        widgets = {
            'NomVille': forms.TextInput(attrs={
                'class': 'form-control',
                'id': 'nomVille',
            }),
            'NomPays': forms.TextInput(attrs={
                'class': 'form-control',
                'id': 'nomPays',
            }), 
        }


class VoyageForm(forms.ModelForm):
    class Meta:
        model = Voyage
        fields = ['Titre', 'Prix', 'image']
        labels = {
            'Titre' : 'Titre du voyage', 
            'Prix' : 'Prix du voyage',
        }
        widgets = {
            'Titre': forms.TextInput(attrs={
                'class': 'form-control',
                'id': 'titre',
            }),
            'Prix': forms.NumberInput(attrs={
                'class': 'form-control',
                'id': 'prix',
                'step': '0.01',  
                'min': '0',      
            }),
            'image': forms.FileInput(attrs={
                'class': 'form-control',
                'id': 'id-image',
                'accept': 'image/*',
            }),
        }



class EtapeForm(forms.ModelForm):
    class Meta:
        model = Etape
        fields = ['ville', 'Nb_Jours']
        labels = {
            'ville' : 'Ville de l''étape', 
            'Nb_Jours' : 'Nombre de jours de l''étape',
        }
        widgets = {
            'ville': forms.TextInput(attrs={
                'class': 'form-control',
                'id': 'ville',
            }),
            'Nb_Jours': forms.TextInput(attrs={
                'class': 'form-control',
                'id': 'nb_jours',
            }), 
        }