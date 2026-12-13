from django.db.models.signals import post_save
from django.dispatch import receiver
from post.models import tip
from post.search import indexer_tip

@receiver(post_save , sender=tip)
def mettre_à_jour_index(sender,instance,**kwargs):
    indexer_tip(instance)

    