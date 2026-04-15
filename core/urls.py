from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('stats/', views.stats, name='stats'),
    path('examen/', views.examen, name='examen'),
    path('don/', views.don, name='don'),
    path('savoir/', views.savoir, name='savoir'),
    path('declaration/', views.declaration, name='declaration'),
    path('connexion/', views.login_view, name='login'),
    path('profile/', views.profile_view, name='profile'),
    path('inscription/', views.register, name='register'),
    path('logout/', views.logout_view, name='logout'),
    # Routes d'administration
    path('ad/examen/liste/', views.examen_liste, name='examen_liste'),
    path('ad/examen/<int:id>/', views.examen_voir, name='examen_voir'),
    path('ad/don/liste/', views.don_liste, name='don_liste'),
    path('ad/don_voir/<int:id>/', views.don_voir, name='don_voir'),
    path('ad/declaration/liste/', views.declaration_liste, name='declaration_liste'),
    path('ad/declaration_voir/<int:id>/', views.declaration_voir, name='declaration_voir'),
    path('ad/savoir/liste/', views.savoir_liste, name='savoir_liste'),
    path('ad/savoir/<int:id>/', views.savoir_voir, name='savoir_voir'),
]
