# backend/api/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Player, Game
from .serializers import PlayerSerializer, GameSerializer

class PlayerList(APIView):
    def get(self, request):
        players = Player.objects.all()
        serializer = PlayerSerializer(players, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = PlayerSerializer(data=request.data)
        if serializer.is_valid():
            player = Player(**serializer.validated_data).save()
            return Response(PlayerSerializer(player).data, status=201)
        return Response(serializer.errors, status=400)
