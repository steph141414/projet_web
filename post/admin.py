from django.contrib import admin
from .models import tip,Game, Commentary, Answer

# Register your models here.

admin.site.register(tip)
admin.site.register(Game)
admin.site.register(Commentary)
admin.site.register(Answer)
