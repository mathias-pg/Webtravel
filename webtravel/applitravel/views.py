from django.shortcuts import render

# Create your views here.

from applitravel.models import Voyage
from applitravel.models import Ville
from applitravel.models import Etape
from applitravel.forms import VilleForm
from applitravel.forms import VoyageForm
from applitravel.forms import EtapeForm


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
    lesVilles = Ville.objects.all()

    return render(
        request,
        'applitravel/voyage.html',
        {
            'voyage': leVoyage, 
            'etapes': lesEtapes,
            'villes' : lesVilles
        },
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
        {
            'nom' : nomV
        }     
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



def ajouterEtape(request, voyage_id):
    form = EtapeForm(request.POST)
    
    if form.is_valid():
        vil = form.cleaned_data['ville']
        nbjours = form.cleaned_data['Nb_Jours']
        voy = Voyage.objects.get(IDVoyage = voyage_id)
        lesEtapes = Etape.objects.filter(voyage = voyage_id)
        lesEtapesduvoyage = [(ligne.ville) for ligne in lesEtapes]
        
        if vil in lesEtapesduvoyage :
            eta = Etape.objects.filter(voyage = voyage_id, ville = vil)
            eta.delete()
        
        newEtape = Etape()
        newEtape.ville = vil
        newEtape.voyage = voy
        newEtape.Nb_Jours = nbjours
        newEtape.save()
        
    leVoyage = Voyage.objects.get(IDVoyage = voyage_id) 
    lesEtapes = Etape.objects.filter(voyage = voyage_id) 
    lesVilles = Ville.objects.all()
        
    return render(
        request,
        'applitravel/voyage.html',
        {
            'voyage': leVoyage, 
            'etapes': lesEtapes,
            'villes' : lesVilles
        }
    )


def supprimerVoyage(request, voyage_id):
    leVoyage = Voyage.objects.get(IDVoyage = voyage_id)
    leVoyage.delete()

    lesVoyages = Voyage.objects.all()

    return render(
        request,
        'applitravel/voyages.html',
        {
            'voyages': lesVoyages,
            'current_page':'voyages'
        }
    )


def afficherFormulaireModificationVoyage(request, voyage_id):
    leVoyage = Voyage.objects.get(IDVoyage = voyage_id)

    return render(
        request,
        'applitravel/formulaireModificationVoyage.html',
        {
            'voyage': leVoyage,
        }
    )


def modifierVoyage(request, voyage_id):
    leVoyage = Voyage.objects.get(IDVoyage = voyage_id)

    form = VoyageForm(request.POST, instance = leVoyage)

    
    if form.is_valid():
        titre = form.cleaned_data['Titre']
        prix = form.cleaned_data['Prix']
        form.save()
    
    return render(
        request,
        'applitravel/traitementFormulaireModificationVoyage.html',
        {
            'titre' : titre,
            'prix' : prix
        }
    )



def supprimerVille(request, ville_id):
    laVille = Ville.objects.get(IDVille = ville_id)
    laVille.delete()

    lesVilles = Ville.objects.all()

    return render(
        request,
        'applitravel/villes.html',
        {
            'villes': lesVilles,
            'current_page':'villes'
        }
    )


def afficherFormulaireModificationVille(request, ville_id):
    laVille = Ville.objects.get(IDVille = ville_id)

    return render(
        request,
        'applitravel/formulaireModificationVille.html',
        {
            'ville': laVille,
        }
    )


def modifierVille(request, ville_id):
    laVille = Ville.objects.get(IDVille = ville_id)

    form = VilleForm(request.POST, instance = laVille)

    
    if form.is_valid():
        nomV = form.cleaned_data['NomVille']
        form.save()
    
    return render(
        request,
        'applitravel/traitementFormulaireModificationVille.html',
        {
            'nom' : nomV
        }
    )


def supprimerEtapeDansVoyage (request, voyage_id, etape_id):
    etape = Etape.objects.get(IDEtape = etape_id)
    etape.delete()

    leVoyage = Voyage.objects.get(IDVoyage = voyage_id)
    lesEtapes = Etape.objects.filter(voyage = voyage_id) 
    lesVilles = Ville.objects.all()

    return render(
        request,
        'applitravel/voyage.html',
        {
            'voyage': leVoyage, 
            'etapes': lesEtapes,
            'villes' : lesVilles
        }
    )



def afficherFormulaireModificationEtape(request, etape_id, voyage_id):
    etape = Etape.objects.get(IDEtape = etape_id)
    leVoyage = Voyage.objects.get(IDVoyage = voyage_id)

    return render(
        request,
        'applitravel/formulaireModificationEtape.html',
        {
            'etape': etape,
            'voyage': leVoyage
        }
    )


def modifierEtape(request, etape_id, voyage_id):
    etape = Etape.objects.get(IDEtape = etape_id)

    form = EtapeForm(request.POST, instance = etape)

    
    if form.is_valid():
        nbjours = form.cleaned_data['Nb_Jours']
        form.save()
        
    
    return render(
        request,
        'applitravel/traitementFormulaireModificationEtape.html',
        {
            'nb_jours': nbjours
        }
    )