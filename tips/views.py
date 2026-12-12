from django.shortcuts import render, redirect, get_object_or_404
from post.models import Commentary, Answer, tip
from post.forms import AnswerForm, CommentaryForm
from django.contrib.auth.decorators import login_required

# Create your views here.
def index(request):
    tips=tip.objects.all()
    recherche=request.GET.get('recherche','')
    tri=request.GET.get('tri','likes_desc')
    if recherche :
        tips=tips.filter(tip_title__icontains=recherche)

    if tri=='likes_desc':
        tips=tips.order_by('-nb_votes')
    elif tri=='likes_asc':
        tips=tips.order_by('nb_votes')
    elif tri=='date_desc':
        tips=tips.order_by('-publication_date')
    elif tri=='date_desc':
        tips=tips.order_by('publication_date')
    
    return render(request, 'tips/index.html', { 'tips': tips , 'recherche':recherche, 'tri':tri})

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


@login_required
def like_tip(request,id):
    tip_obj=get_object_or_404(tip, id=id)

    profile=request.user.profile

    if tip_obj.liked_by.filter(id=profile.id).exists():
        tip_obj.liked_by.remove(profile)

    else :
        tip_obj.liked_by.add(profile)

    return redirect('detail_tip', id=tip_obj.id)