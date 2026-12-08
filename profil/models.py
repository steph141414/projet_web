from django.db import models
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

class Role(models.TextChoices):
    CL = "client", "Client"
    AD = "admin", "Administrateur"
    MO = "Modo", "Modérateur"

class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile")
    nom_joueur = models.CharField(max_length=(50))
    biographie = models.TextField(max_length=300, blank=True)
    plateforme_de_jeu = models.CharField(max_length=50, blank=True)
    avatar = models.ImageField(upload_to="avatars/", blank=True, null=True)
    langue_parle = models.CharField(max_length=10, choices=Language.choices, default=Language.FR, blank=True,)
    droit = models.CharField(max_length=10, choices = Role.choices, default=Role.CL)
    def __str__(self):
        return self.nom_joueur or self.user.username


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_or_save_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)
    else:
        instance.profile.save()