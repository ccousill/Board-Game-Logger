# backend/api/urls.py
from django.urls import path
from .views import PlayerList, PlayerDetail

urlpatterns = [
    path('players/', PlayerList.as_view(), name='player-list'),
    path('players/<str:name>/', PlayerDetail.as_view(), name='player-detail'),
]
