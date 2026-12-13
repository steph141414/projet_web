from django.urls import path
from . import views


urlpatterns = [
    path('',views.index, name='post'),
    path('ajouter-jeu/', views.add_game, name='add_game'),
]