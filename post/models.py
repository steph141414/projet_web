from django.db import models

# Create your models here.
class tip(models.Model) :
    tip_title = models.CharField(max_length=200)
    tip_text = models.CharField(max_length=2000)
    publication_date = models.DateTimeField(auto_now_add=True)
    nb_votes = models.IntegerField(default=0)
    img_tip = models.ImageField(upload_to='media/',blank=False,null=True)
    tip_game=models.CharField(max_length=40, default="gta6")

    def __str__(self):
            return self.tip_title




    