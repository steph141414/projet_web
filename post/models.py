from django.db import models

# Create your models here.
class tips(models.Model) {
    tips_title = models.CharField(max_length=200)
    tips_text = models.CharField(max_length=2000)
    publication_date = models.DateTimeField('date published')
    nb_votes = models.IntegerField(default=0)
}