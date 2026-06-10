from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.hashers import make_password
from django.core.validators import EmailValidator
import re

class User(models.Model):
    USER_TYPE_CHOICES = [
        ('candidate', 'Candidat'),
        ('recruiter', 'Recruteur'),
    ]
    
    EXPERIENCE_CHOICES = [
        ('junior', 'Débutant (0-2 ans)'),
        ('intermediate', 'Intermédiaire (2-5 ans)'),
        ('senior', 'Senior (5-10 ans)'),
        ('expert', 'Expert (10+ ans)'),
    ]
    
    SECTOR_CHOICES = [
        ('tech', 'Technologies'),
        ('finance', 'Finance'),
        ('healthcare', 'Santé'),
        ('education', 'Éducation'),
        ('marketing', 'Marketing'),
        ('other', 'Autre'),
    ]
    
    COMPANY_SIZE_CHOICES = [
        ('startup', '1-10 employés'),
        ('small', '11-50 employés'),
        ('medium', '51-200 employés'),
        ('large', '200+ employés'),
    ]
    
    SIGNUP_METHOD_CHOICES = [
        ('form', 'Formulaire'),
        ('google', 'Google'),
        ('linkedin', 'LinkedIn'),
    ]

    # Champs principaux
    user_type = models.CharField(max_length=20, choices=USER_TYPE_CHOICES, default='candidate')
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(max_length=255, unique=True)
    phone = models.CharField(max_length=20)
    password_hash = models.CharField(max_length=255)
    confirm_password_hash = models.CharField(max_length=255)
    
    # Champs optionnels pour candidats
    experience = models.CharField(max_length=20, choices=EXPERIENCE_CHOICES, null=True, blank=True)
    sector = models.CharField(max_length=50, choices=SECTOR_CHOICES, null=True, blank=True)
    
    # Champs optionnels pour recruteurs
    company = models.CharField(max_length=255, null=True, blank=True)
    position = models.CharField(max_length=100, null=True, blank=True)
    company_size = models.CharField(max_length=20, choices=COMPANY_SIZE_CHOICES, null=True, blank=True)
    
    # Autres champs
    terms = models.BooleanField(default=False)
    newsletter = models.BooleanField(default=False)
    signup_method = models.CharField(max_length=20, choices=SIGNUP_METHOD_CHOICES, default='form')
    
    # Champ pour activer/désactiver le compte
    is_active = models.BooleanField(default=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        # Hacher les mots de passe avant la sauvegarde
        if self.password_hash and not self.password_hash.startswith('pbkdf2_'):
            self.password_hash = make_password(self.password_hash)
        if self.confirm_password_hash and not self.confirm_password_hash.startswith('pbkdf2_'):
            self.confirm_password_hash = make_password(self.confirm_password_hash)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.email})"

    class Meta:
        db_table = 'user'

        ###################################################################"recruteur/ajouter une offre"




from django.db import models

class OffreEmploi(models.Model):
    # Informations Générales
    job_title = models.CharField(max_length=255)
    contract_type = models.CharField(max_length=50, choices=[
        ('CDI', 'CDI'),
        ('CDD', 'CDD'),
        ('Stage', 'Stage'),
        ('Alternance', 'Alternance'),
        ('Freelance', 'Freelance')
    ])
    location = models.CharField(max_length=255)
    company_name = models.CharField(max_length=255)
    sector = models.CharField(max_length=255, blank=True)
    reference = models.CharField(max_length=100, blank=True)
    company_description = models.TextField(blank=True)

    # Description du Poste
    job_description = models.TextField()
    missions = models.TextField(blank=True)
    context = models.CharField(max_length=50, blank=True, choices=[
        ('creation', 'Création de poste'),
        ('remplacement', 'Remplacement'),
        ('expansion', 'Expansion')
    ])

    # Profil Recherché
    education = models.CharField(max_length=255, blank=True)
    experience = models.CharField(max_length=255, blank=True)
    hierarchy_level = models.CharField(max_length=50, blank=True, choices=[
        ('junior', 'Junior'),
        ('senior', 'Senior'),
        ('manager', 'Manager'),
        ('director', 'Directeur')
    ])
    languages = models.CharField(max_length=255, blank=True)
    technical_skills = models.TextField(blank=True)
    soft_skills = models.TextField(blank=True)
    specific_tools = models.TextField(blank=True)

    # Conditions de Travail
    work_time = models.CharField(max_length=50, blank=True, choices=[
        ('temps-plein', 'Temps plein'),
        ('temps-partiel', 'Temps partiel'),
        ('horaires-flexibles', 'Horaires flexibles')
    ])
    remote_work = models.CharField(max_length=50, blank=True, choices=[
        ('none', 'Pas de télétravail'),
        ('hybrid', 'Hybride'),
        ('full-remote', '100% télétravail'),
        ('occasional', 'Télétravail occasionnel')
    ])
    travel = models.CharField(max_length=255, blank=True)
    salary = models.CharField(max_length=100, blank=True)
    start_date = models.DateField(null=True, blank=True)
    contract_duration = models.CharField(max_length=100, blank=True)
    benefits = models.TextField(blank=True)
    specific_criteria = models.TextField(blank=True)

    # Processus de Candidature
    application_method = models.TextField(blank=True)
    cv_upload = models.FileField(upload_to='cvs/', blank=True, null=True)
    contact_email = models.EmailField()
    contact_name = models.CharField(max_length=255, blank=True)
    application_deadline = models.DateField(null=True, blank=True)
    diversity = models.TextField(blank=True)

    # Champ is_active ajouté ici
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'OffreEmploi'
        verbose_name = 'Offre d\'emploi'
        verbose_name_plural = 'Offres d\'emploi'

    def __str__(self):
        return f"{self.job_title} - {self.company_name} ({'Active' if self.is_active else 'Inactive'})"
   ###################################candidat
   ####################################"gerer profil des candidat"

from django.db import models

class ProfilCandidat(models.Model):
    # Informations Personnelles
    full_name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)
    address = models.CharField(max_length=255)

    # Informations sur la Candidature
    job_title = models.CharField(max_length=255)
    job_reference = models.CharField(max_length=100, blank=True, null=True)

    # Formation et Qualifications
    education_level = models.CharField(max_length=50, choices=[
        ('bac', 'Bac'),
        ('bac+2', 'Bac+2'),
        ('bac+3', 'Bac+3'),
        ('bac+5', 'Master/Bac+5'),
        ('doctorat', 'Doctorat')
    ])
    main_diploma = models.CharField(max_length=255, blank=True, null=True)
    institution = models.CharField(max_length=255, blank=True, null=True)
    graduation_year = models.IntegerField(blank=True, null=True)
    certifications = models.TextField(blank=True, null=True)

    # Expérience Professionnelle
    total_experience = models.CharField(max_length=50, choices=[
        ('0-1', 'Moins de 1 an'),
        ('1-2', '1-2 ans'),
        ('3-5', '3-5 ans'),
        ('5-10', '5-10 ans'),
        ('10+', 'Plus de 10 ans')
    ], blank=True, null=True)

    # Expérience précédente 1
    exp1_position = models.CharField(max_length=255, blank=True, null=True)
    exp1_company = models.CharField(max_length=255, blank=True, null=True)
    exp1_start = models.DateField(blank=True, null=True)
    exp1_end = models.DateField(blank=True, null=True)
    exp1_missions = models.TextField(blank=True, null=True)

    # Expérience précédente 2
    exp2_position = models.CharField(max_length=255, blank=True, null=True)
    exp2_company = models.CharField(max_length=255, blank=True, null=True)
    exp2_start = models.DateField(blank=True, null=True)
    exp2_end = models.DateField(blank=True, null=True)
    exp2_missions = models.TextField(blank=True, null=True)

    # Compétences
    technical_skill1 = models.CharField(max_length=100, blank=True, null=True)
    technical_level1 = models.CharField(max_length=50, choices=[
        ('debutant', 'Débutant'),
        ('intermediaire', 'Intermédiaire'),
        ('avance', 'Avancé'),
        ('expert', 'Expert')
    ], blank=True, null=True)
    technical_skill2 = models.CharField(max_length=100, blank=True, null=True)
    technical_level2 = models.CharField(max_length=50, choices=[
        ('debutant', 'Débutant'),
        ('intermediaire', 'Intermédiaire'),
        ('avance', 'Avancé'),
        ('expert', 'Expert')
    ], blank=True, null=True)
    technical_skill3 = models.CharField(max_length=100, blank=True, null=True)
    technical_level3 = models.CharField(max_length=50, choices=[
        ('debutant', 'Débutant'),
        ('intermediaire', 'Intermédiaire'),
        ('avance', 'Avancé'),
        ('expert', 'Expert')
    ], blank=True, null=True)
    soft_skills = models.TextField(blank=True, null=True)
    language1 = models.CharField(max_length=100, blank=True, null=True)
    language_level1 = models.CharField(max_length=50, choices=[
        ('notions', 'Notions'),
        ('courant', 'Courant'),
        ('bilingue', 'Bilingue'),
        ('natif', 'Natif')
    ], blank=True, null=True)
    language2 = models.CharField(max_length=100, blank=True, null=True)
    language_level2 = models.CharField(max_length=50, choices=[
        ('notions', 'Notions'),
        ('courant', 'Courant'),
        ('bilingue', 'Bilingue'),
        ('natif', 'Natif')
    ], blank=True, null=True)

    # Documents et Pièces Jointes
    cv = models.FileField(upload_to='cvs/', blank=True, null=True)
    portfolio = models.FileField(upload_to='portfolios/', blank=True, null=True)
    motivation_letter = models.TextField(blank=True, null=True)

    # Conditions et Disponibilité
    availability = models.DateField(blank=True, null=True)
    mobility = models.CharField(max_length=50, choices=[
        ('oui', 'Oui'),
        ('non', 'Non'),
        ('regional', 'Régionale uniquement')
    ], blank=True, null=True)
    salary_expectations = models.CharField(max_length=100, blank=True, null=True)

    # Consentement et Statut
    consent = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True, verbose_name="Profil actif")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'profilcandidat'
        verbose_name = 'Profil Candidat'
        verbose_name_plural = 'Profils Candidats'

    def __str__(self):
        return f"{self.full_name} - {self.job_title}"