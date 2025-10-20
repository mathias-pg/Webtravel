from django.shortcuts import render

# Create your views here.

from applitravel.models import Voyage
from applitravel.models import Ville
from applitravel.models import Etape
from applitravel.forms import VilleForm
from applitravel.forms import VoyageForm
from applitravel.forms import EtapeForm
from django.contrib.auth.models import User
from applicompte.models import TravelUser


def voyages(request):
    user = None
    if request.user.is_authenticated:
        user = TravelUser.objects.get(id = request.user.id)

    lesVoyages = Voyage.objects.all()

    return render(
        request,
        'applitravel/voyages.html',
        {
            'voyages': lesVoyages,
            'current_page':'voyages',
            'user' : user
        }
    )

def villes(request):
    user = None


    if request.user.is_staff:
        lesVilles = Ville.objects.all()
        user = TravelUser.objects.get(id = request.user.id)
        return render(
            request,
            'applitravel/villes.html',
            {
                'villes': lesVilles, 
                'user': user,
                'current_page':'villes',
            },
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



def voyage(request, voyage_id):
    user = TravelUser.objects.get(id = request.user.id)
    leVoyage = Voyage.objects.get(IDVoyage = voyage_id)
    lesEtapes = Etape.objects.filter(voyage = voyage_id)
    lesVilles = Ville.objects.all()

    return render(
        request,
        'applitravel/voyage.html',
        {
            'voyage': leVoyage, 
            'etapes': lesEtapes,
            'villes' : lesVilles,
            'user' : user
        },
    )


def formulaireCreationVille(request):
    user = None

    if request.user.is_staff:
        form = VilleForm()
        user = TravelUser.objects.get(id = request.user.id)
        return render(
            request,
            'applitravel/formulaireCreationVille.html', 
            {
                'form' : form,
                'current_page' : 'creer_ville'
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




def CreerVille(request):
    user = None

    if request.user.is_staff:
        form = VilleForm(request.POST)

        if form.is_valid():
            nomV = form.cleaned_data['NomVille']
            form.save()
        
        return render(
            request,
            'applitravel/traitementFormulaireCreationVille.html', 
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





def formulaireCreationVoyage(request):
    user = None

    if request.user.is_staff:
        form = VoyageForm()

        return render(
            request,
            'applitravel/formulaireCreationVoyage.html', 
            {
                'form' : form,
                'current_page' : 'creer_voyage'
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





def CreerVoyage(request):
    user = None

    if request.user.is_staff:
        form = VoyageForm(request.POST, request.FILES)

        if form.is_valid():
            titre = form.cleaned_data['Titre']
            prix = form.cleaned_data['Prix']
            form.save()
        
        return render(
            request,
            'applitravel/traitementFormulaireCreationVoyage.html',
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




def ajouterEtape(request, voyage_id):
    user = None

    if request.user.is_staff:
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




def supprimerVoyage(request, voyage_id):
    user = None

    if request.user.is_staff:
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





def afficherFormulaireModificationVoyage(request, voyage_id):
    user = None

    if request.user.is_staff:
        leVoyage = Voyage.objects.get(IDVoyage = voyage_id)

        return render(
            request,
            'applitravel/formulaireModificationVoyage.html',
            {
                'voyage': leVoyage,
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


    


def modifierVoyage(request, voyage_id):
    user = None

    if request.user.is_staff:
        leVoyage = Voyage.objects.get(IDVoyage = voyage_id)

        form = VoyageForm(request.POST, request.FILES, instance = leVoyage)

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


    



def supprimerVille(request, ville_id):
    user = None

    if request.user.is_staff:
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


    


def afficherFormulaireModificationVille(request, ville_id):
    user = None

    if request.user.is_staff:
        laVille = Ville.objects.get(IDVille = ville_id)

        return render(
            request,
            'applitravel/formulaireModificationVille.html',
            {
                'ville': laVille,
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




def modifierVille(request, ville_id):
    user = None

    if request.user.is_staff:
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




def supprimerEtapeDansVoyage (request, voyage_id, etape_id):
    user = None

    if request.user.is_staff:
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






def afficherFormulaireModificationEtape(request, etape_id, voyage_id):
    user = None

    if request.user.is_staff:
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





def modifierEtape(request, etape_id, voyage_id):
    user = None

    if request.user.is_staff:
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


