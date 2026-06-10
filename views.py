from django.shortcuts import render
from django.urls import reverse

def index(request):
    return render(request, 'index.html')


def connexion_view(request):
    return render(request, 'jobnet/connexion.html')

def inscription_view(request):
    return render(request, 'jobnet/inscription.html')



# ===============================================
# 3. VIEWS.PY - À placer dans jobnet/views.py
# ===============================================

from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import HttpResponseForbidden, HttpResponseRedirect, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.views.generic import View
from .forms import InscriptionForm
from .models import User
import json

def inscription_view(request):
    """
    Vue pour gérer l'affichage et le traitement du formulaire d'inscription
    """
    if request.method == 'POST':
        form = InscriptionForm(request.POST)
        
        if form.is_valid():
            try:
                # Sauvegarder l'inscription
                user = form.save()
                
                messages.success(
                    request, 
                    f'Inscription réussie ! Bienvenue {user.first_name} {user.last_name}. '
                    f'Un email de confirmation a été envoyé à {user.email}.'
                )
                
                # Redirection vers la page de connexion ou tableau de bord
                return redirect('inscription_success')
                
            except Exception as e:
                messages.error(
                    request, 
                    'Une erreur est survenue lors de l\'enregistrement. Veuillez réessayer.'
                )
                print(f"Erreur d'inscription: {e}")  # Pour le débogage
        else:
            # Afficher les erreurs de validation
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = InscriptionForm()
    
    return render(request, 'jobnet/inscription.html', {'form': form})


def inscription_success_view(request):
    """
    Vue de confirmation d'inscription réussie
    """
    return render(request, 'jobnet/inscription_success.html')


@csrf_exempt
def inscription_ajax_view(request):
    """
    Vue AJAX pour traitement asynchrone du formulaire
    """
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            form = InscriptionForm(data)
            
            if form.is_valid():
                user = form.save()
                return JsonResponse({
                    'success': True,
                    'message': f'Inscription réussie ! Bienvenue {user.first_name}.',
                    'redirect_url': '/inscription-success/'
                })
            else:
                return JsonResponse({
                    'success': False,
                    'errors': form.errors,
                    'message': 'Veuillez corriger les erreurs ci-dessous.'
                })
                
        except json.JSONDecodeError:
            return JsonResponse({
                'success': False,
                'message': 'Données invalides'
            })
        except Exception as e:
            return JsonResponse({
                'success': False,
                'message': 'Une erreur est survenue lors de l\'enregistrement.'
            })
    
    return JsonResponse({'success': False, 'message': 'Méthode non autorisée'})

##############################################################

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import check_password
from django.contrib.auth.models import User as AuthUser  # Import du modèle auth_user
from .models import User  # Import du modèle

# ... (autres vues existantes comme index, inscription_view, etc.)

def connexion_view(request):
    """
    Vue pour gérer l'affichage et le traitement du formulaire de connexion.
    - GET : Affiche le formulaire de connexion.
    - POST : Vérifie l'email et le mot de passe, connecte l'utilisateur via session,
             et redirige vers le dashboard approprié basé sur user_type ou admin.
    """
    if request.method == 'POST':
        email = request.POST.get('email')  # Récupère l'email du formulaire
        password = request.POST.get('password')  # Récupère le mot de passe clair

        try:
            # Recherche l'utilisateur par email dans la table 'user'
            user = User.objects.get(email=email)
            
            # Vérifie si le mot de passe fourni correspond au hash stocké
            if check_password(password, user.password_hash):
                # Vérifie si l'utilisateur est actif (pour candidat et recruteur uniquement)
                if user.user_type in ['candidate', 'recruiter'] and not user.is_active:
                    messages.error(request, 'Votre compte est inactif. Contactez l\'administrateur.')
                    return render(request, 'jobnet/connexion.html')
                
                # Connexion réussie : Stocke l'ID utilisateur dans la session
                request.session['user_id'] = user.id
                request.session['user_type'] = user.user_type  # Pour facile accès au type
                
                messages.success(request, 'Connexion réussie ! Bienvenue.')
                
                # Redirection basée sur user_type
                if user.user_type == 'candidate':
                    return redirect('dashboard_candidat')  # Assumant URL configurée
                elif user.user_type == 'recruiter':
                    return redirect('dashboard_recruteur')  # Assumant URL configurée
            else:
                # Mot de passe incorrect
                messages.error(request, 'Mot de passe incorrect.')
        except User.DoesNotExist:
            # Vérifie si l'utilisateur est un administrateur dans auth_user
            try:
                admin_user = AuthUser.objects.get(email=email)
                if admin_user.check_password(password):
                    # Connexion réussie pour admin : Stocke l'ID et type admin dans la session
                    request.session['user_id'] = admin_user.id
                    request.session['user_type'] = 'admin'
                    messages.success(request, 'Connexion réussie ! Bienvenue, administrateur.')
                    return redirect('dashboard_admin')  # Assumant URL configurée
                else:
                    messages.error(request, 'Mot de passe incorrect pour l\'administrateur.')
            except AuthUser.DoesNotExist:
                # Email non trouvé dans les deux tables
                messages.error(request, 'Aucun compte trouvé avec cet email.')
    else:
        # Méthode GET : Affiche simplement la page
        pass  # Pas de formulaire Django ici, car validation côté client/serveur simple

    return render(request, 'jobnet/connexion.html')


def dashboard_candidat_view(request):
    if 'user_id' not in request.session or request.session['user_type'] != 'candidate':
        return redirect('connexion')
    
    # Vérifie si l'utilisateur est actif
    try:
        user = User.objects.get(id=request.session['user_id'])
        if not user.is_active:
            messages.error(request, 'Votre compte est inactif. Contactez l\'administrateur.')
            request.session.flush()  # Déconnexion de l'utilisateur
            return redirect('connexion')
    except User.DoesNotExist:
        messages.error(request, 'Utilisateur non trouvé.')
        request.session.flush()
        return redirect('connexion')
    
    return render(request, 'candidat/dashbord_candidat.html')


def dashboard_recruteur_view(request):
    if 'user_id' not in request.session or request.session['user_type'] != 'recruiter':
        return redirect('connexion')
    
    # Vérifie si l'utilisateur est actif
    try:
        user = User.objects.get(id=request.session['user_id'])
        if not user.is_active:
            messages.error(request, 'Votre compte est inactif. Contactez l\'administrateur.')
            request.session.flush()  # Déconnexion de l'utilisateur
            return redirect('connexion')
    except User.DoesNotExist:
        messages.error(request, 'Utilisateur non trouvé.')
        request.session.flush()
        return redirect('connexion')
    
    return render(request, 'recruteur/dashbord_recruteur.html')


def dashboard_admin_view(request):
    if 'user_id' not in request.session or request.session['user_type'] != 'admin':
        return redirect('connexion')
    
    return render(request, 'admin/dashbord_admin.html')


def logout_view(request):
    request.session.flush()  # Efface la session
    messages.success(request, 'Déconnexion réussie.')
    return redirect('connexion')

#################################recruteur
###################"gerer les offres"

from django.shortcuts import render, redirect
from .forms import OffreEmploiForm
from .models import OffreEmploi

def ajouter_offre_emploi(request):
    if request.method == 'POST':
        form = OffreEmploiForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('job_offer_success')  # Redirect to a success page or another view
    else:
        form = OffreEmploiForm()
    
    return render(request, 'recruteur/ajouter_offre_emploi.html', {'form': form})

def job_offer_success(request):
    return render(request, 'success.html', {'message': 'Offre d\'emploi publiée avec succès !'})

def job_offer_list(request):
    job_offers = OffreEmploi.objects.all()
    return render(request, 'recruteur/job_offer_list.html', {'job_offers': job_offers})

def job_offer_detail(request, pk):
    job_offer = OffreEmploi.objects.get(pk=pk)
    return render(request, 'recruteur/job_offer_detail.html', {'job_offer': job_offer})

from django.shortcuts import render, get_object_or_404
def job_offer_delete(request, pk):
    job_offer = get_object_or_404(OffreEmploi, pk=pk)
    if request.method == 'POST':
        job_offer.delete()
        return redirect('job_offer_list')
    return render(request, 'recruteur/job_offer_delete.html', {'job_offer': job_offer})

def job_offer_edit(request, pk):
    job_offer = get_object_or_404(OffreEmploi, pk=pk)
    if request.method == 'POST':
        form = OffreEmploiForm(request.POST, request.FILES, instance=job_offer)
        if form.is_valid():
            form.save()
            return redirect('job_offer_detail', pk=job_offer.pk)
    else:
        form = OffreEmploiForm(instance=job_offer)
    return render(request, 'recruteur/job_offer_edit.html', {'form': form, 'job_offer': job_offer})


################################""gerer les candidatures

def gestion_candidature(request):
    candidats = ProfilCandidat.objects.values(
        'full_name',
        'cv',
        'email',
        'phone',
        'motivation_letter'
    )
    return render(request, 'recruteur/gestion_candidature.html', {'candidats': candidats})

def gestion_candidature(request):
    candidats = ProfilCandidat.objects.all()  # Récupérer tous les candidats
    return render(request, 'recruteur/gestion_candidature.html', {'candidats': candidats})


def accept_candidat(request, candidat_id):
    candidat = get_object_or_404(ProfilCandidat, id=candidat_id)
    candidat.status = 'ACCEPTED'
    candidat.save()
    return HttpResponseRedirect(reverse('gestion_candidature'))

def reject_candidat(request, candidat_id):
    candidat = get_object_or_404(ProfilCandidat, id=candidat_id)
    candidat.status = 'REJECTED'
    candidat.save()
    return HttpResponseRedirect(reverse('gestion_candidature'))


##############################################"candidat"
###########################creer profil candidat


def creer_profil_candidat(request):
    return render(request, 'candidat/creer_profil_candidat.html')

from .forms import ProfilCandidatForm
from .models import ProfilCandidat
from django.contrib import messages

def creer_profil_candidat(request):
    if request.method == 'POST':
        form = ProfilCandidatForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Votre candidature a été envoyée avec succès !')
            return redirect('candidature_success')
        else:
            messages.error(request, 'Veuillez corriger les erreurs dans le formulaire.')
    else:
        form = ProfilCandidatForm()

    return render(request, 'candidat/creer_profil_candidat.html', {'form': form})

def candidature_success(request):
    return render(request, 'candidature_success.html')

def candidature_list_view(request):
    candidats = ProfilCandidat.objects.all()
    return render(request, 'candidat/candidature_list.html', {'candidats': candidats})

def candidature_detail_view(request, pk):
    candidat = ProfilCandidat.objects.get(pk=pk)
    return render(request, 'candidat/candidature_detail.html', {'candidat': candidat})

def candidature_edit_view(request, pk):
    candidat = ProfilCandidat.objects.get(pk=pk)
    if request.method == 'POST':
        form = ProfilCandidatForm(request.POST, request.FILES, instance=candidat)
        if form.is_valid():
            form.save()
            messages.success(request, 'La candidature a été modifiée avec succès.')
            return redirect('candidature_detail', pk=candidat.pk)
        else:
            messages.error(request, 'Veuillez corriger les erreurs dans le formulaire.')
    else:
        form = ProfilCandidatForm(instance=candidat)
    return render(request, 'candidat/candidature_edit.html', {'form': form, 'candidat': candidat})

def candidature_toggle_active_view(request, pk):
    if request.method == 'POST':
        try:
            candidat = ProfilCandidat.objects.get(pk=pk)
            candidat.is_active = not candidat.is_active
            candidat.save()
            status = "activé" if candidat.is_active else "désactivé"
            messages.success(request, f'Le profil a été {status} avec succès.')
        except ProfilCandidat.DoesNotExist:
            messages.error(request, 'La candidature n’existe pas.')
        return redirect(request.POST.get('next', 'candidature_list'))
    return redirect('candidature_list')

#######################"rechercher emplois (candidat)"
def rechercher_emplois_view(request):
    return render(request, 'candidat/rechercher_emplois.html')


from .forms import JobSearchForm

def rechercher_emplois_view(request):
    # Initialiser le formulaire
    form = JobSearchForm(request.GET or None)
    offres = OffreEmploi.objects.all()

    if form.is_valid():
        # Récupérer les données du formulaire
        contract_type = form.cleaned_data.get('contract_type')
        location = form.cleaned_data.get('location')
        sector = form.cleaned_data.get('sector')
        education = form.cleaned_data.get('education')
        salary = form.cleaned_data.get('salary')

        # Filtrer les offres en fonction des critères
        if contract_type:
            offres = offres.filter(contract_type=contract_type)
        if location:
            offres = offres.filter(location__icontains=location)
        if sector:
            offres = offres.filter(sector=sector)
        if education:
            offres = offres.filter(education=education)
        if salary:
            offres = offres.filter(salary__gte=salary)

    context = {
        'form': form,
        'offres': offres,
    }
    return render(request, 'candidat/rechercher_emplois.html', context)



##################################################admin
###########################"gerer comptes"

def activer(request):
    return render(request, 'admin/activer.html')
def supprimer(request):
    return render(request, 'admin/supprimer.html')
def modifier(request):
    return render(request, 'admin/modifier.html')

from django.shortcuts import render, redirect
from django.urls import reverse
from .models import User

def activer(request):
    user_type = request.GET.get('user_type', '')
    if user_type:
        users = User.objects.filter(user_type=user_type)
    else:
        users = User.objects.all()
    return render(request, 'admin/activer.html', {'users': users, 'user_type': user_type})

def toggle_view(request, user_id):
    if request.method == 'POST':
        # Vérification des permissions
        if not request.user.is_authenticated or not request.user.is_staff:
            return HttpResponseForbidden("Vous n'êtes pas autorisé à effectuer cette action.")

        # Récupération de l'utilisateur
        user = get_object_or_404(User, id=user_id)
        
        # Bascule de l'état actif de l'utilisateur
        user.is_active = not user.is_active
        user.save()
        return redirect(reverse('activer'))

    return redirect(reverse('activer'))

def supprimer(request):
    """
    Vue pour afficher les utilisateurs (candidats et recruteurs) et gérer leur suppression.
    - GET : Affiche la liste des utilisateurs avec last_name, email, et user_type.
    - POST : Supprime un utilisateur si is_active=False.
    """
    # Vérifie si l'utilisateur est admin
    if 'user_id' not in request.session or request.session['user_type'] != 'admin':
        messages.error(request, 'Accès refusé. Vous devez être administrateur.')
        return redirect('connexion')

    if request.method == 'POST':
        user_id = request.POST.get('user_id')
        try:
            user = User.objects.get(id=user_id)
            # Vérifie si l'utilisateur est un candidat ou recruteur et s'il est inactif
            if user.user_type in ['candidate', 'recruiter'] and not user.is_active:
                user.delete()
                messages.success(request, f'Utilisateur {user.email} supprimé avec succès.')
            else:
                messages.error(request, 'Impossible de supprimer un utilisateur actif.')
        except User.DoesNotExist:
            messages.error(request, 'Utilisateur non trouvé.')
        return redirect('supprimer')

    # Récupère tous les utilisateurs candidats et recruteurs
    users = User.objects.filter(user_type__in=['candidate', 'recruiter']).values('id', 'last_name', 'email', 'user_type', 'is_active')
    return render(request, 'admin/supprimer.html', {'users': users})



from django.contrib.auth.hashers import make_password
def modifier(request):
    """
    Vue pour afficher et modifier les utilisateurs (candidats et recruteurs).
    - GET : Affiche la liste des utilisateurs avec last_name, email, user_type, phone.
    - POST : Modifie last_name, email, phone, et éventuellement password_hash si fourni.
    """
    # Vérifie si l'utilisateur est admin
    if 'user_id' not in request.session or request.session['user_type'] != 'admin':
        messages.error(request, 'Accès refusé. Vous devez être administrateur.')
        return redirect('connexion')

    if request.method == 'POST':
        user_id = request.POST.get('user_id')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        try:
            user = User.objects.get(id=user_id)
            # Vérifie si l'utilisateur est un candidat ou recruteur
            if user.user_type not in ['candidate', 'recruiter']:
                messages.error(request, 'Type d\'utilisateur non valide.')
                return redirect('modifier')

            # Validation des champs
            if not email or '@' not in email:
                messages.error(request, 'L\'email doit être valide.')
                return redirect('modifier')
            if phone and not phone.replace(' ', '').replace('-', '').isdigit():
                messages.error(request, 'Le numéro de téléphone doit contenir uniquement des chiffres.')
                return redirect('modifier')

            # Mise à jour des champs
            user.last_name = last_name
            user.email = email
            user.phone = phone if phone else user.phone  # Ne modifie pas si vide

            # Mise à jour du mot de passe si fourni
            if password and confirm_password:
                if password == confirm_password:
                    user.password_hash = make_password(password)
                    user.confirm_password_hash = user.password_hash  # Identique pour cohérence
                else:
                    messages.error(request, 'Les mots de passe ne correspondent pas.')
                    return redirect('modifier')
            elif password or confirm_password:
                messages.error(request, 'Veuillez fournir les deux mots de passe pour modification.')
                return redirect('modifier')

            user.save()
            messages.success(request, f'Utilisateur {user.email} modifié avec succès.')
        except User.DoesNotExist:
            messages.error(request, 'Utilisateur non trouvé.')
        return redirect('modifier')

    # Récupère tous les utilisateurs candidats et recruteurs
    users = User.objects.filter(user_type__in=['candidate', 'recruiter']).values('id', 'last_name', 'email', 'user_type', 'phone')
    return render(request, 'admin/modifier.html', {'users': users})

###################################gerer les offres par admin

def activer_offre(request):
    return render(request, 'admin/activer_offre.html')
def supprimer_offre(request):
    return render(request, 'admin/supprimer_offre.html')

from django.shortcuts import render, redirect, get_object_or_404
from .models import OffreEmploi
from django.urls import reverse

def activer_offre(request):
    offres = OffreEmploi.objects.all()
    return render(request, 'admin/activer_offre.html', {'offres': offres})

def toggle_offre_status(request, offre_id):
    offre = get_object_or_404(OffreEmploi, id=offre_id)
    offre.is_active = not offre.is_active
    offre.save()
    return redirect('activer_offre') 

def supprimer_offre(request):
    # Retrieve the job offer or return 404 if not found
    offre = get_object_or_404(OffreEmploi,)
    
    if request.method == 'POST':
        # Check if the offer is inactive before allowing deletion
        if not offre.is_active:
            offre.delete()
            messages.success(request, f"L'offre '{offre.job_title}' a été supprimée avec succès.")
            return redirect('supprimer_offre')
        else:
            messages.error(request, "Impossible de supprimer une offre active.")
    
    # Render the template with the offer details for GET request
    return render(request, 'admin/supprimer_offre.html', {'offre': offre})