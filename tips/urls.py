from django.urls import path
from . import views


urlpatterns = [
    path('',views.index, name='tips'),
    path('<int:id>/', views.detail_tip, name='detail_tip'),
]

