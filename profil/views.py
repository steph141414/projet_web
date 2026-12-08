from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .forms import ProfileUpdateForm, SignUpForm
from .models import Profile


def inscription(request):
    if request.methode == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("profiles:edit")
    else:
        form = SignUpForm()
    return render(request, "profiles/signup.html", {"form": form})


def profile_detail(request, username):
    profile = get_object_or_404(Profile, user__username=username)
    return render(request, "profiles/detail.html", {"profile": profile})


@login_required
def profile_edit(request):
    profile = request.user.profile
    if request.method == "POST":
        form = ProfileUpdateForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect("profiles:detail", username=request.user.username)
    else:
        form = ProfileUpdateForm(instance=profile)
    return render(request, "profiles/edit.html", {"form": form})