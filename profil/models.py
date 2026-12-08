from django.db import models

# Create your models here.
from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver

class Language(models.TextChoices):
    FR = "fr", "Français"
    EN = "en", "Anglais"
    ES = "es", "Espagnol"
    DE = "de", "Allemand"
    IT = "it", "Italien"
    PT = "pt", "Portugais"
    JA = "ja", "Japonais"
    KO = "ko", "Coréen"
    RU = "ru", "Russe"
    MA = "ma", "Mandarin"
    AR = "ar", "Arabe"
    AU = "au", "Autre"


class Profile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile",
    )
    nom_joueur = models.CharField(max_length=(50))
    biographie = models.TextField(max_length=300, blank=True)
    favorite_platform = models.CharField(max_length=50, blank=True)
    avatar = models.ImageField(upload_to="avatars/", blank=True, null=True)
"""
    langue_parlé = gamer_tag = models.CharField(max_length=50, blank=True)
    bio = models.TextField(max_length=300, blank=True)
    favorite_platform = models.CharField(max_length=50, blank=True)
    spoken_language = models.CharField(max_length=10, choices=Language.choices, default=Language.FR, blank=True,

    def __str__(self):
        return self.gamer_tag or self.user.username
"""

@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_or_save_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)
    else:
        instance.profile.save()