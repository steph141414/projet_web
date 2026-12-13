from django.shortcuts import render, redirect, get_object_or_404
from post.models import Commentary, Answer, tip, Game
from post.forms import AnswerForm, CommentaryForm
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from post.search import rechercher_tips


# Create your views here.
def index(request):
    tips = tip.objects.all()
    jeux = Game.objects.all().order_by('game_name')
    recherche = request.GET.get('recherche', '')
    tri = request.GET.get('tri', 'likes_desc')
    jeu_selectionne = request.GET.get('jeu', '')

    if recherche:
        tips = rechercher_tips(recherche)

    if jeu_selectionne:
        tips = tips.filter(tip_game__id=jeu_selectionne)

    if tri == 'likes_desc':
        tips = tips.order_by('-nb_votes')
    elif tri == 'likes_asc':
        tips = tips.order_by('nb_votes')
    elif tri == 'date_desc':
        tips = tips.order_by('-publication_date')
    elif tri == 'date_asc':
        tips = tips.order_by('publication_date')

    return render(request, 'tips/index.html', {
        'tips': tips,
        'jeux': jeux,
        'recherche': recherche,
        'tri': tri,
        'jeu_selectionne': jeu_selectionne,
    })

def detail_tip(request, id):
    tip2=get_object_or_404(tip, id=id)

    if request.user.is_authenticated:
        profile = request.user.profile
        already_liked = tip2.liked_by.filter(id=profile.id).exists()

    else :
        already_liked = False

    return render(request, 'tips/detail_tip.html', { 'tip' : tip2 , 'already_liked': already_liked })




def add_answer(request,id):
    commentary=get_object_or_404(Commentary, id=id)

    if request.method == 'POST' :
        answer_form=AnswerForm(request.POST)

        if answer_form.is_valid() :
            answer = answer_form.save(commit=False)
            answer.commentary=commentary
            answer.profile = request.user.profile
            answer.save()

            return redirect('detail_tip', id=commentary.tip.id)

    else :
        answer_form=AnswerForm()

    return render(request, 'tips/add_answer.html', { 'commentary' :commentary, 'answer_form' :answer_form })

def add_commentary(request,id):
    tip3=get_object_or_404(tip, id=id)

    if request.method == 'POST' :
        commentary_form= CommentaryForm(request.POST)

        if commentary_form.is_valid():
            commentary = commentary_form.save(commit=False)
            commentary.profile = request.user.profile
            commentary.tip = tip3
            commentary.nb_likes=0
            commentary.save()

            return redirect('detail_tip', id=tip3.id)

    else :
        commentary_form=CommentaryForm()


    return render(request, 'tips/add_comment.html', {'tip' :tip3, 'commentary_form': commentary_form})

def like_tip(request, id):
    tip_obj = get_object_or_404(tip, id=id)
    if request.method == 'POST':
        liked_tips = request.session.get('liked_tips', [])
        if id in liked_tips:
            tip_obj.nb_votes = max(0, tip_obj.nb_votes - 1)
            liked_tips.remove(id)
        else:
            tip_obj.nb_votes += 1
            liked_tips.append(id)
        tip_obj.save()
        request.session['liked_tips'] = liked_tips
    return redirect('detail_tip', id=id)

@login_required
def delete_tip(request, id):
    tip_obj = get_object_or_404(tip, id=id)
    droit_utilisateur = getattr(getattr(request.user, 'profile', None), 'droit', None)

    if droit_utilisateur not in ['Admin', 'Modo']:
        raise PermissionDenied

    if request.method == 'POST':
        tip_obj.delete()
        return redirect('tips')

    return redirect('detail_tip', id=id)

@login_required
def delete_commentary(request, id):
    commentary_obj = get_object_or_404(Commentary, id=id)
    tip_id = commentary_obj.tip.id
    droit_utilisateur = getattr(getattr(request.user, 'profile', None), 'droit', None)

    if droit_utilisateur not in ['Admin', 'Modo']:
        raise PermissionDenied

    if request.method == 'POST':
        commentary_obj.delete()

    return redirect('detail_tip', id=tip_id)

@login_required
def delete_answer(request, id):
    answer_obj = get_object_or_404(Answer, id=id)
    tip_id = answer_obj.commentary.tip.id
    droit_utilisateur = getattr(getattr(request.user, 'profile', None), 'droit', None)

    if droit_utilisateur not in ['Admin', 'Modo']:
        raise PermissionDenied

    if request.method == 'POST':
        answer_obj.delete()

    return redirect('detail_tip', id=tip_id)
