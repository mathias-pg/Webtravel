from django.urls import path
from django.contrib.auth import views as auth_views
from applistats import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('stats/revenus/', views.revenus),
    path('stats/ventes/', views.ventes),
]

