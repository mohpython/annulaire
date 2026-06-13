import random
from django.db import models

class Contact(models.Model):
    class Category(models.TextChoices):
        WORK = 'work', 'Professionnel'
        FAMILY = 'family', 'Famille'
        FRIENDS = 'friends', 'Amis'
        OTHER = 'other', 'Autre'

    AVATAR_COLORS = [
        ('indigo', 'Indigo (#4f46e5 -> #7c3aed)'),
        ('emerald', 'Émeraude (#10b981 -> #059669)'),
        ('rose', 'Rose (#f43f5e -> #e11d48)'),
        ('amber', 'Ambre (#f59e0b -> #d97706)'),
        ('cyan', 'Cyan (#06b6d4 -> #0891b2)'),
        ('violet', 'Violet (#8b5cf6 -> #7c3aed)'),
    ]

    first_name = models.CharField(max_length=100, verbose_name="Prénom")
    last_name = models.CharField(max_length=100, verbose_name="Nom")
    email = models.EmailField(blank=True, verbose_name="E-mail")
    phone = models.CharField(max_length=20, verbose_name="Téléphone")
    company = models.CharField(max_length=100, blank=True, verbose_name="Entreprise")
    job_title = models.CharField(max_length=100, blank=True, verbose_name="Poste")
    category = models.CharField(
        max_length=20,
        choices=Category.choices,
        default=Category.OTHER,
        verbose_name="Catégorie"
    )
    notes = models.TextField(blank=True, verbose_name="Notes")
    avatar_color = models.CharField(
        max_length=20,
        choices=AVATAR_COLORS,
        blank=True,
        verbose_name="Couleur de l'avatar"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Date d'ajout")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Date de modification")

    class Meta:
        ordering = ['last_name', 'first_name']
        verbose_name = "Contact"
        verbose_name_plural = "Contacts"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    def save(self, *args, **kwargs):
        if not self.avatar_color:
            self.avatar_color = random.choice([c[0] for c in self.AVATAR_COLORS])
        super().save(*args, **kwargs)

    @property
    def initials(self):
        first = self.first_name[0].upper() if self.first_name else ''
        last = self.last_name[0].upper() if self.last_name else ''
        return f"{first}{last}"
