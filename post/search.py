from post.models import SearchWord, tip
from django.db.models import Count, Q

def decouper_titre(titre):
    titre=titre.lower()
    mots=titre.split()
    return mots

def indexer_tip(tip_obj):
    mots= set(decouper_titre(tip_obj.tip_title))

    for mot in tip_obj.search_words.all() :
        mot.tips.remove(tip_obj)

    for mot in mots :
        objet, created = SearchWord.objects.get_or_create(word=mot)
        objet.tips.add(tip_obj)


def rechercher_tips(recherche):
    mots= set(decouper_titre(recherche))

    if not mots :
        return tip.objects.none()

    tips=tip.objects.filter(search_words__word__in=mots).annotate(
        nb_mots_trouves=Count(
            'search_words',
            filter=Q(search_words__word__in=mots),
            distinct=True,
        )
    ).filter(nb_mots_trouves=len(mots))

    return tips