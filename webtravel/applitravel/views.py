from django.shortcuts import render

# Create your views here.

from applitravel.models import Voyage
from applitravel.models import Ville
from applitravel.models import Etape
from applitravel.forms import VilleForm
from applitravel.forms import VoyageForm


def voyages(request):
    lesVoyages = Voyage.objects.all()

    return render(
        request,
        'applitravel/voyages.html',
        {
            'voyages': lesVoyages,
            'current_page':'voyages'
        }
    )

def villes(request):
    lesVilles = Ville.objects.all()

    return render(
        request,
        'applitravel/villes.html',
        {
            'villes': lesVilles,
            'current_page':'villes'
        }
    )



def voyage(request, voyage_id):
    leVoyage = Voyage.objects.get(IDVoyage = voyage_id)
    lesEtapes = Etape.objects.filter(voyage = voyage_id)

    return render(
        request,
        'applitravel/voyage.html',
        {'voyage': leVoyage, 
         'etapes': lesEtapes},
    )


def formulaireCreationVille(request):
    form = VilleForm()

    return render(
        request,
        'applitravel/formulaireCreationVille.html', 
        {
            'form' : form,
            'current_page' : 'creer_ville'
        }
    )



def CreerVille(request):
    form = VilleForm(request.POST)

    if form.is_valid():
        nomV = form.cleaned_data['NomVille']
        form.save()
    
    return render(
        request,
        'applitravel/traitementFormulaireCreationVille.html',
        {'nom' : nomV}
    )




def formulaireCreationVoyage(request):
    form = VoyageForm()

    return render(
        request,
        'applitravel/formulaireCreationVoyage.html', 
        {
            'form' : form,
            'current_page' : 'creer_voyage'
        }
    )



def CreerVoyage(request):
    form = VoyageForm(request.POST)

    if form.is_valid():
        titre = form.cleaned_data['Titre']
        prix = form.cleaned_data['Prix']
        form.save()
    
    return render(
        request,
        'applitravel/traitementFormulaireCreationVoyage.html',
        {
            'titre' : titre,
            'prix' : prix
        }
    )