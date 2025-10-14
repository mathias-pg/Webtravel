
from django.urls import path
from django.contrib.auth import views as auth_views
from applicompte import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('login/', auth_views.LoginView.as_view(template_name='applicompte/login.html'), name='login'),
    path('logout/', views.deconnexion, name='logout'),
    path('connexion/', views.connexion),
    path('user/update', views.formulaireProfil),
    path('user/updated', views.traitementFormulaireProfil),
]


urlpatterns += static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)