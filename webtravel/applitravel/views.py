from django.shortcuts import render

# Create your views here.

from applitravel.models import Voyage
from applitravel.models import Ville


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
