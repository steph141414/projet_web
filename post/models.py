from django.db import models
from profil.models import Profile

class Game(models.Model):
    game_name = models.CharField(max_length=60, unique=True)
    img_game = models.ImageField( upload_to='games/', blank=True, null=True)

    def __str__(self):
        return self.game_name

# Create your models here.
class tip(models.Model) :
    profile=models.ForeignKey(
            Profile,
            on_delete=models.CASCADE,
            related_name='tips2',
            default=1
        )
    tip_title = models.CharField(max_length=200)
    tip_text = models.TextField()
    publication_date = models.DateTimeField(auto_now_add=True)
    nb_votes = models.IntegerField(default=0)
    img_tip = models.ImageField(upload_to='media/',blank=True,null=True)
    tip_game = models.ForeignKey(
        Game,
        on_delete=models.CASCADE,
        related_name='tips',
    )

    liked_by = models.ManyToManyField(
        Profile,
        related_name='liked_tips',
        blank=True
    )


    def __str__(self):
        return self.tip_title
    
class TipImage(models.Model):
    tip = models.ForeignKey(
        tip,
        on_delete=models.CASCADE,
        related_name='images'
    )
    image = models.ImageField(upload_to='media/')

    def __str__(self):
        return f"Image pour {self.tip.tip_title}"

class Commentary(models.Model):
    profile=models.ForeignKey(
                Profile,
                on_delete=models.CASCADE,
                related_name='commentaries',
                default=1
            )
    tip = models.ForeignKey(
        tip,
        on_delete=models.CASCADE,
        related_name='commentaries'
    ) 

    commentary_text=models.TextField(max_length=500)
    publication_date=models.DateTimeField(auto_now_add=True)
    nb_likes=models.IntegerField(default=0)

    liked_by = models.ManyToManyField(
            Profile,
            related_name='liked_commentaries',
            blank=True
        )
    

    def __str__(self):
        return f"Commentaire sur {self.tip.tip_title}"

class Answer(models.Model):
    profile=models.ForeignKey(
                Profile,
                on_delete=models.CASCADE,
                related_name='answers',
                default=1
            )
    commentary=models.ForeignKey(
        Commentary,
        on_delete=models.CASCADE,
        related_name='answers'
    )
    answer_text=models.TextField(max_length=200)
    publication_date=models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Réponse au commentaire {self.commentary.id}"

class SearchWord(models.Model):
    word=models.CharField(max_length=100,unique=True)

    tips=models.ManyToManyField(
        tip,
        related_name='search_words',
        blank=True
    )

    def __str__(self):
        return self.word

