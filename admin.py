from django.contrib import admin
from .models import User

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'user_type', 'company', 'created_at')
    list_filter = ('user_type', 'experience', 'sector', 'company_size', 'terms', 'newsletter', 'created_at')
    search_fields = ('first_name', 'last_name', 'email', 'company')
    readonly_fields = ('password_hash', 'confirm_password_hash', 'created_at', 'updated_at')
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('Informations personnelles', {
            'fields': ('user_type', 'first_name', 'last_name', 'email', 'phone')
        }),
        ('Mots de passe', {
            'fields': ('password_hash', 'confirm_password_hash'),
            'classes': ('collapse',)
        }),
        ('Informations professionnelles - Candidat', {
            'fields': ('experience', 'sector'),
            'classes': ('collapse',)
        }),
        ('Informations professionnelles - Recruteur', {
            'fields': ('company', 'position', 'company_size'),
            'classes': ('collapse',)
        }),
        ('Préférences', {
            'fields': ('terms', 'newsletter', 'signup_method')
        }),
        ('Dates', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def has_delete_permission(self, request, obj=None):
        # Limiter la suppression aux superutilisateurs
        return request.user.is_superuser