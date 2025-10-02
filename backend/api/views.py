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
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)

class PlayerDetail(APIView):
    def get(self, request, name):
        try:
            player = Player.objects.get(name=name)
        except Player.DoesNotExist:
            return Response(status=404)
        serializer = PlayerSerializer(player)
        return Response(serializer.data)

    def put(self, request, pk):
        try:
            player = Player.objects.get(pk=pk)
        except Player.DoesNotExist:
            return Response(status=404)
        serializer = PlayerSerializer(player, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    def delete(self, request, pk):
        try:
            player = Player.objects.get(pk=pk)
        except Player.DoesNotExist:
            return Response(status=404)
        player.delete()
        return Response(status=204)
