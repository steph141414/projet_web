from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.core.exceptions import PermissionDenied
from .forms import Inscription, MaJ_Profile
from .models import Profile, Role


def inscription(request):
    if request.method == "POST":
        form = Inscription(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.get_or_create(user=user)
            login(request, user)
            return redirect("profil:detail", username=user.username)
    else:
        form = Inscription()
    return render(request, "profil/inscription.html", {"form": form})


def profile_detail(request, username):
    profile = get_object_or_404(Profile, user__username=username)
    return render(request, "profil/detail.html", {"profile": profile})


@login_required
def profile_edit(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    if request.method == "POST":
        form = MaJ_Profile(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect("profil:detail", username=request.user.username)
    else:
        form = MaJ_Profile(instance=profile)
    return render(request, "profil/edit.html", {"form": form})


@login_required
def profile_redirect(request):
    return redirect("profil:detail", username=request.user.username)

@login_required
def profile_delete(request, username):
    target_profile = get_object_or_404(Profile, user__username=username)
    current_profile = getattr(request.user, "profile", None)

    if not current_profile or current_profile.droit not in [Role.AD, Role.MO]:
        raise PermissionDenied

    if current_profile.droit == Role.MO and target_profile.droit == Role.AD:
        raise PermissionDenied

    if request.method == "POST":
        target_user = target_profile.user
        target_user.delete() 
        return redirect("accueil")

    return redirect("profil:detail", username=username)


@login_required
def profile_change_role(request, username):
    target_profile = get_object_or_404(Profile, user__username=username)
    current_profile = getattr(request.user, "profile", None)

    if not current_profile or current_profile.droit != Role.AD or target_profile.droit == Role.AD:
        raise PermissionDenied

    if request.method == "POST":
        nouveau_droit = request.POST.get("droit")
        if nouveau_droit in [Role.CL, Role.MO, Role.AD]:
            target_profile.droit = nouveau_droit
            target_profile.save()

    return redirect("profil:detail", username=username)
