from django.urls import path
from django.contrib.auth import views as auth_views
from applipanier import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('panier', views.afficherPanier),
    path('voyages/<int:IDVoyage>/buy/', views.ajouterVoyageAuPanier),
    path('panier/<int:IDVoyage>/delete/', views.retirerDuPanier),
    path('panier/<int:IDVoyage>/decrease/', views.retirerUnVoyageDuPanier),
    path('panier/delete/', views.viderPanier),
    path('panier/pay/', views.payerPanier),
    path('customers/', views.clients),
    path('allorders/', views.historiqueToutesCommandes),
    path('orders/<int:User_ID>', views.historiqueCommandesClient),
]


