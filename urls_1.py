from django.urls import path
from .views import index
from . import views  # importer les vues
from .views import connexion_view, dashboard_candidat_view, dashboard_recruteur_view, logout_view
from .views import ajouter_offre_emploi
from .views import creer_profil_candidat


urlpatterns = [
    path('', index, name='index'),
    path('connexion/', views.connexion_view, name='connexion'),
    path('inscription/', views.inscription_view, name='inscription'),


    path('inscription-success/', views.inscription_success_view, name='inscription_success'),
    path('inscription-ajax/', views.inscription_ajax_view, name='inscription_ajax'),
    path('dashboard-candidat/', dashboard_candidat_view, name='dashboard_candidat'),
    path('dashboard-recruteur/', dashboard_recruteur_view, name='dashboard_recruteur'),
    path('dashboard/admin/', views.dashboard_admin_view, name='dashboard_admin'),
    path('logout/', logout_view, name='logout'),

#############################################recruteur
#################"gerer les offres"

 path('ajouter_offre_emploi/', ajouter_offre_emploi, name='ajouter_offre_emploi'),
 path('success/', views.job_offer_success, name='job_offer_success'),

path('offers/', views.job_offer_list, name='job_offer_list'),
path('offers/<int:pk>/', views.job_offer_detail, name='job_offer_detail'),
path('offers/<int:pk>/delete/', views.job_offer_delete, name='job_offer_delete'),
path('offers/<int:pk>/edit/', views.job_offer_edit, name='job_offer_edit'),

#################"gerer les candidatures"

 path('gestion_candidature/', views.gestion_candidature, name='gestion_candidature'),
path('accept-candidat/<int:candidat_id>/', views.accept_candidat, name='accept_candidat'),
path('reject-candidat/<int:candidat_id>/', views.reject_candidat, name='reject_candidat'),



#######################################""candidat
#################################"gerer le profil du candidat"

 path('creer-profil/', views.creer_profil_candidat, name='creer_profil'),
 path('success/', views.candidature_success, name='candidature_success'),
     path('candidatures/', views.candidature_list_view, name='candidature_list'),
    path('candidature/<int:pk>/', views.candidature_detail_view, name='candidature_detail'),
    path('candidature/<int:pk>/edit/', views.candidature_edit_view, name='candidature_edit'),
    path('candidature/<int:pk>/toggle-active/', views.candidature_toggle_active_view, name='candidature_toggle_active'),
    path('rechercher_emplois/', views.rechercher_emplois_view, name='rechercher_emplois'),    


    #####################################admin
    #####################"gerer les comptes"

     path('activer/', views.activer, name='activer'),
     path('supprimer/', views.supprimer, name='supprimer'),
     path('modifier/', views.modifier, name='modifier'),
 path('activer/toggle/<int:user_id>/', views.toggle_view, name='toggle'), 


     path('activer_offre/', views.activer_offre, name='activer_offre'),
     path('supprimer_offre/', views.supprimer_offre, name='supprimer_offre'),
     path('offres/<int:offre_id>/toggle/', views.toggle_offre_status, name='toggle_offre_status'),

]
