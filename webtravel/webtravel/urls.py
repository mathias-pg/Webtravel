"""
URL configuration for webtravel project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from applitravel import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('voyages/', views.voyages),
    path('villes/', views.villes),
    path('voyages/<int:voyage_id>', views.voyage),
    path('villes/add', views.formulaireCreationVille),
    path('villes/create', views.CreerVille),
    path('voyages/add', views.formulaireCreationVoyage),
    path('voyages/create', views.CreerVoyage),
    path('voyages/<int:voyage_id>/addVoyage', views.ajouterEtape),
    path('voyages/<int:voyage_id>/delete', views.supprimerVoyage),
    path('voyages/<int:voyage_id>/update', views.afficherFormulaireModificationVoyage),
    path('voyages/<int:voyage_id>/updated', views.modifierVoyage),

    path('villes/<int:ville_id>/delete', views.supprimerVille),
    path('villes/<int:ville_id>/update', views.afficherFormulaireModificationVille),
    path('villes/<int:ville_id>/updated', views.modifierVille),

    path('voyages/<int:voyage_id>/deleteEtape/<int:etape_id>', views.supprimerEtapeDansVoyage),
    path('voyages/<int:voyage_id>/updateEtape/<int:etape_id>', views.afficherFormulaireModificationEtape),
    path('voyages/<int:voyage_id>/updateEtape/<int:etape_id>/updated', views.modifierEtape)
]


urlpatterns += static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)


