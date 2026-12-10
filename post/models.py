from django.db import models


class Game(models.Model):
    game_name = models.CharField(max_length=60, unique=True)
    img_game = models.ImageField( upload_to='games/', blank=True, null=True)

    def __str__(self):
        return self.game_name

# Create your models here.
class tip(models.Model) :
    tip_title = models.CharField(max_length=200)
    tip_text = models.CharField(max_length=2000)
    publication_date = models.DateTimeField(auto_now_add=True)
    nb_votes = models.IntegerField(default=0)
    img_tip = models.ImageField(upload_to='media/',blank=False,null=True)
    tip_game = models.ForeignKey(
        Game,
        on_delete=models.CASCADE,
        related_name='tips'
    )

    def __str__(self):
        return self.tip_title









    