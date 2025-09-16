from django.shortcuts import render

# Create your views here.

from applitravel.models import Voyage
from applitravel.models import Ville
from applitravel.models import Etape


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