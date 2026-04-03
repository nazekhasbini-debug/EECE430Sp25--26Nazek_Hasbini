from django.urls import path
from . import views

urlpatterns = [
    path('', views.player_list, name='player_list'),
    path('add/', views.player_create, name='player_create'),
    path('update/<int:id>/', views.player_update, name='player_update'),
    path('delete/<int:id>/', views.player_delete, name='player_delete'),
]