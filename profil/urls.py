from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

app_name = "profiles"

urlpatterns = [
    path("inscription/", views.inscription, name="signup"),
    path("connexion/", auth_views.LoginView.as_view(template_name="profiles/connecter.html"), name="login",),
    path("deconnexion/", auth_views.LogoutView.as_view(), name="logout"),
    path("modifier/", views.profile_edit, name="edit"),
    path("<str:username>/", views.profile_detail, name="detail"),
]