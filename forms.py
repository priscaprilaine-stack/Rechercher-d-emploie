
from django import forms
from django.core.exceptions import ValidationError
from .models import User
import re

class InscriptionForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Créez un mot de passe',
            'id': 'password'
        }),
        min_length=8,
        help_text='Le mot de passe doit contenir au moins 8 caractères'
    )
    
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Confirmez votre mot de passe',
            'id': 'confirmPassword'
        }),
        label='Confirmer le mot de passe'
    )

    class Meta:
        model = User
        fields = [
            'user_type', 'first_name', 'last_name', 'email', 'phone',
            'experience', 'sector', 'company', 'position', 'company_size',
            'terms', 'newsletter'
        ]
        widgets = {
            'user_type': forms.HiddenInput(),
            'first_name': forms.TextInput(attrs={
                'placeholder': 'Votre prénom',
                'id': 'firstName'
            }),
            'last_name': forms.TextInput(attrs={
                'placeholder': 'Votre nom',
                'id': 'lastName'
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'votre.email@exemple.com',
                'id': 'email'
            }),
            'phone': forms.TextInput(attrs={
                'placeholder': '+237 6 52 34 56 78',
                'id': 'phone'
            }),
            'experience': forms.Select(attrs={'id': 'experience'}),
            'sector': forms.Select(attrs={'id': 'sector'}),
            'company': forms.TextInput(attrs={
                'placeholder': 'Nom de votre entreprise',
                'id': 'company'
            }),
            'position': forms.TextInput(attrs={
                'placeholder': 'Ex: RH, Recruteur',
                'id': 'position'
            }),
            'company_size': forms.Select(attrs={'id': 'companySize'}),
            'terms': forms.CheckboxInput(attrs={'id': 'terms'}),
            'newsletter': forms.CheckboxInput(attrs={'id': 'newsletter'}),
        }

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        # Validation du numéro de téléphone camerounais
        if phone and not re.match(r'^\+?237[0-9]{8,9}$|^[0-9]{9}$', phone.replace(' ', '')):
            raise ValidationError('Numéro de téléphone invalide')
        return phone

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if email and User.objects.filter(email=email).exists():
            raise ValidationError('Cette adresse email est déjà utilisée')
        return email

    def clean_confirm_password(self):
        password = self.cleaned_data.get('password')
        confirm_password = self.cleaned_data.get('confirm_password')
        
        if password and confirm_password and password != confirm_password:
            raise ValidationError('Les mots de passe ne correspondent pas')
        
        return confirm_password

    def clean(self):
        cleaned_data = super().clean()
        user_type = cleaned_data.get('user_type')
        
        # Validation conditionnelle pour les recruteurs
        if user_type == 'recruiter':
            company = cleaned_data.get('company')
            if not company:
                raise ValidationError('Le nom de l\'entreprise est requis pour les recruteurs')
        
        # Validation des conditions d'utilisation
        terms = cleaned_data.get('terms')
        if not terms:
            raise ValidationError('Vous devez accepter les conditions d\'utilisation')
        
        return cleaned_data

    def save(self, commit=True):
        instance = super().save(commit=False)
        
        # Définir les mots de passe
        instance.password_hash = self.cleaned_data['password']
        instance.confirm_password_hash = self.cleaned_data['confirm_password']
        instance.signup_method = 'form'
        
        if commit:
            instance.save()
        return instance
    

    #############################################"""""recruteur ajouter une offre

    from django import forms
from .models import OffreEmploi

class OffreEmploiForm(forms.ModelForm):
    class Meta:
        model = OffreEmploi
        fields = [
            'job_title', 'contract_type', 'location', 'company_name', 'sector', 'reference', 'company_description',
            'job_description', 'missions', 'context',
            'education', 'experience', 'hierarchy_level', 'languages', 'technical_skills', 'soft_skills', 'specific_tools',
            'work_time', 'remote_work', 'travel', 'salary', 'start_date', 'contract_duration', 'benefits', 'specific_criteria',
            'application_method', 'cv_upload', 'contact_email', 'contact_name', 'application_deadline', 'diversity'
        ]
        widgets = {
            'job_title': forms.TextInput(attrs={'required': True}),
            'contract_type': forms.Select(attrs={'required': True}),
            'location': forms.TextInput(attrs={'required': True, 'placeholder': 'Ville, Région'}),
            'company_name': forms.TextInput(attrs={'required': True}),
            'sector': forms.TextInput(attrs={'placeholder': 'ex: Informatique, Santé, Commerce'}),
            'reference': forms.TextInput(attrs={'placeholder': 'Code ou numéro de référence'}),
            'company_description': forms.Textarea(attrs={'placeholder': 'Brève description de l\'entreprise'}),
            'job_description': forms.Textarea(attrs={'required': True, 'placeholder': 'Résumé des missions principales et responsabilités'}),
            'missions': forms.Textarea(attrs={'placeholder': 'Détail des tâches spécifiques'}),
            'context': forms.Select(),
            'education': forms.TextInput(attrs={'placeholder': 'ex: Bac+3, Diplôme d\'ingénieur'}),
            'experience': forms.TextInput(attrs={'placeholder': 'ex: 2-3 ans d\'expérience'}),
            'hierarchy_level': forms.Select(),
            'languages': forms.TextInput(attrs={'placeholder': 'ex: Anglais courant, Espagnol niveau B2'}),
            'technical_skills': forms.Textarea(attrs={'placeholder': 'Logiciels, langages de programmation, certifications...'}),
            'soft_skills': forms.Textarea(attrs={'placeholder': 'Gestion de projet, travail en équipe, autonomie, rigueur...'}),
            'specific_tools': forms.Textarea(attrs={'placeholder': 'Logiciels, équipements, technologies utilisés'}),
            'work_time': forms.Select(),
            'remote_work': forms.Select(),
            'travel': forms.TextInput(attrs={'placeholder': 'Fréquence et zones de déplacement'}),
            'salary': forms.TextInput(attrs={'placeholder': 'ex: 35-45fcfa, Selon profil'}),
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'contract_duration': forms.TextInput(attrs={'placeholder': 'Si CDD, stage ou alternance'}),
            'benefits': forms.Textarea(attrs={'placeholder': 'Primes, mutuelle, tickets restaurant, formations internes...'}),
            'specific_criteria': forms.Textarea(attrs={'placeholder': 'Permis de conduire, disponibilité immédiate, autres exigences...'}),
            'application_method': forms.Textarea(attrs={'placeholder': 'CV, lettre de motivation, portfolio...'}),
            'cv_upload': forms.FileInput(attrs={'accept': '.pdf,.doc,.docx'}),
            'contact_email': forms.EmailInput(attrs={'required': True}),
            'contact_name': forms.TextInput(),
            'application_deadline': forms.DateInput(attrs={'type': 'date'}),
            'diversity': forms.Textarea(attrs={'placeholder': 'Message sur l\'engagement de l\'entreprise envers la diversité (optionnel)'})
        }
    
    #######################################""candidat
    ########################################"gerer profil des candidat"

    from django import forms
from .models import ProfilCandidat

class ProfilCandidatForm(forms.ModelForm):
    class Meta:
        model = ProfilCandidat
        fields = [
            'full_name', 'email', 'phone', 'address',
            'job_title', 'job_reference',
            'education_level', 'main_diploma', 'institution', 'graduation_year', 'certifications',
            'total_experience',
            'exp1_position', 'exp1_company', 'exp1_start', 'exp1_end', 'exp1_missions',
            'exp2_position', 'exp2_company', 'exp2_start', 'exp2_end', 'exp2_missions',
            'technical_skill1', 'technical_level1', 'technical_skill2', 'technical_level2',
            'technical_skill3', 'technical_level3', 'soft_skills',
            'language1', 'language_level1', 'language2', 'language_level2',
            'cv', 'portfolio', 'motivation_letter',
            'availability', 'mobility', 'salary_expectations',
            'consent'
        ]
        widgets = {
            'full_name': forms.TextInput(attrs={'placeholder': 'Prénom Nom'}),
            'email': forms.EmailInput(attrs={'placeholder': 'votre.email@exemple.com'}),
            'phone': forms.TextInput(attrs={'placeholder': '+33 6 12 34 56 78'}),
            'address': forms.TextInput(attrs={'placeholder': 'Ville, Pays'}),
            'job_title': forms.TextInput(attrs={'placeholder': 'Poste auquel vous postulez'}),
            'job_reference': forms.TextInput(attrs={'placeholder': 'Code ou numéro de référence'}),
            'education_level': forms.Select(attrs={'required': True}),
            'main_diploma': forms.TextInput(attrs={'placeholder': 'Nom du diplôme obtenu'}),
            'institution': forms.TextInput(attrs={'placeholder': 'Université/École'}),
            'graduation_year': forms.NumberInput(attrs={'placeholder': '2023', 'min': 1980, 'max': 2030}),
            'certifications': forms.Textarea(attrs={'placeholder': 'TOEIC, certifications techniques, formations spécialisées...'}),
            'total_experience': forms.Select(),
            'exp1_position': forms.TextInput(attrs={'placeholder': 'Poste occupé'}),
            'exp1_company': forms.TextInput(attrs={'placeholder': 'Employeur précédent'}),
            'exp1_start': forms.DateInput(attrs={'type': 'month'}),
            'exp1_end': forms.DateInput(attrs={'type': 'month'}),
            'exp1_missions': forms.Textarea(attrs={'placeholder': 'Brève description des responsabilités'}),
            'exp2_position': forms.TextInput(attrs={'placeholder': 'Poste occupé'}),
            'exp2_company': forms.TextInput(attrs={'placeholder': 'Employeur précédent'}),
            'exp2_start': forms.DateInput(attrs={'type': 'month'}),
            'exp2_end': forms.DateInput(attrs={'type': 'month'}),
            'exp2_missions': forms.Textarea(attrs={'placeholder': 'Brève description des responsabilités'}),
            'technical_skill1': forms.TextInput(attrs={'placeholder': 'ex: JavaScript, Photoshop...'}),
            'technical_level1': forms.Select(),
            'technical_skill2': forms.TextInput(attrs={'placeholder': 'ex: Python, Excel...'}),
            'technical_level2': forms.Select(),
            'technical_skill3': forms.TextInput(attrs={'placeholder': 'ex: SQL, AutoCAD...'}),
            'technical_level3': forms.Select(),
            'soft_skills': forms.Textarea(attrs={'placeholder': 'Gestion de projet, travail en équipe, leadership, communication...'}),
            'language1': forms.TextInput(attrs={'placeholder': 'ex: Anglais'}),
            'language_level1': forms.Select(),
            'language2': forms.TextInput(attrs={'placeholder': 'ex: Espagnol'}),
            'language_level2': forms.Select(),
            'cv': forms.FileInput(attrs={'accept': '.pdf,.doc,.docx'}),
            'portfolio': forms.FileInput(attrs={'accept': '.pdf,.zip,.rar'}),
            'motivation_letter': forms.Textarea(attrs={'placeholder': 'Rédigez votre lettre de motivation ici ou joignez un fichier...', 'rows': 6}),
            'availability': forms.DateInput(attrs={'type': 'date'}),
            'mobility': forms.Select(),
            'salary_expectations': forms.TextInput(attrs={'placeholder': 'ex: 35-45K€, Selon grille, À négocier'}),
            'consent': forms.CheckboxInput(),
        }

    def clean(self):
        cleaned_data = super().clean()
        consent = cleaned_data.get('consent')
        if not consent:
            self.add_error('consent', 'Vous devez accepter le traitement des données personnelles.')
        return cleaned_data
    
    # jobnet/forms.py
from django import forms

class JobSearchForm(forms.Form):
    CONTRACT_TYPES = [
        ('', 'Tous'),
        ('CDI', 'CDI'),
        ('CDD', 'CDD'),
        ('Stage', 'Stage'),
        ('Alternance', 'Alternance'),
    ]

    SECTORS = [
        ('', 'Tous'),
        ('Informatique', 'Informatique'),
        ('Finance', 'Finance'),
        ('Santé', 'Santé'),
        ('Éducation', 'Éducation'),
    ]

    EDUCATION_LEVELS = [
        ('', 'Tous'),
        ('Bac', 'Bac'),
        ('Bac+2', 'Bac+2'),
        ('Bac+3', 'Bac+3'),
        ('Bac+5', 'Bac+5'),
    ]

    contract_type = forms.ChoiceField(
        choices=CONTRACT_TYPES,
        required=False,
        label="Type de Contrat",
        widget=forms.Select(attrs={'id': 'contract_type', 'name': 'contract_type'})
    )
    location = forms.CharField(
        max_length=100,
        required=False,
        label="Localisation",
        widget=forms.TextInput(attrs={'id': 'location', 'name': 'location', 'placeholder': 'Ex: Paris, France'})
    )
    sector = forms.ChoiceField(
        choices=SECTORS,
        required=False,
        label="Secteur",
        widget=forms.Select(attrs={'id': 'sector', 'name': 'sector'})
    )
    education = forms.ChoiceField(
        choices=EDUCATION_LEVELS,
        required=False,
        label="Niveau d'Éducation",
        widget=forms.Select(attrs={'id': 'education', 'name': 'education'})
    )
    salary = forms.IntegerField(
        required=False,
        label="Salaire Minimum (€)",
        widget=forms.TextInput(attrs={'id': 'salary', 'name': 'salary', 'placeholder': 'Ex: 30000'})
    )