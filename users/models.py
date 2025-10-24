from django.db import models

class User(models.Model):
    name = models.CharField(max_length=255, verbose_name="Nom")
    email = models.EmailField(unique=True, verbose_name="Email")
    phone = models.CharField(max_length=50, blank=True, null=True, verbose_name="Téléphone")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Créé le")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Modifié le")

    class Meta:
        db_table = 'users_django'
        ordering = ['-id']
        verbose_name = "Utilisateur"
        verbose_name_plural = "Utilisateurs"
        indexes = [
            models.Index(fields=['email'], name='users_django_email_idx'),
        ]

    def __str__(self):
        return f"{self.name} ({self.email})"
