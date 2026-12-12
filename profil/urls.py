
from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

app_name = "profil"

urlpatterns = [
    path("inscription/", views.inscription, name="signup"),
    path(
        "connexion/",
        auth_views.LoginView.as_view(template_name="profil/connecter.html"),
        name="login"
    ),
    path(
        "deconnexion/",
        auth_views.LogoutView.as_view(next_page="profil:login"),
        name="logout"
    ),
    path("modifier/", views.profile_edit, name="edit"),
    path("redirection/", views.profile_redirect, name="redirect"),
    path("<str:username>/supprimer/", views.profile_delete, name="delete"),
    path("<str:username>/droits/", views.profile_change_role, name="change_role"),
    path("<str:username>/", views.profile_detail, name="detail"),
]
