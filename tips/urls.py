from django.urls import path
from . import views


urlpatterns = [
    path('',views.index, name='tips'),
    path('<int:id>/', views.detail_tip, name='detail_tip'),
    path('<int:id>/add_answer',views.add_answer,name='add_answer'),
    path('<int:id>/add_commentary',views.add_commentary, name='add_commentary'),
    path('<int:id>/like/', views.like_tip, name='like_tip'),
    path('<int:id>/supprimer/', views.delete_tip, name='delete_tip'),
    path('commentaire/<int:id>/supprimer/', views.delete_commentary, name='delete_commentary'),
    path('reponse/<int:id>/supprimer/', views.delete_answer, name='delete_answer'),
]



