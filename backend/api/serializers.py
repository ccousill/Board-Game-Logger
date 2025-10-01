# backend/api/serializers.py
from rest_framework import serializers
from .models import Player, Game

class PlayerSerializer(serializers.Serializer):
    id = serializers.CharField(read_only=True)
    name = serializers.CharField()
    games_won = serializers.IntegerField()
    games_played = serializers.IntegerField()

    def create(self, validated_data):
        return Player(**validated_data).save()

class GameSerializer(serializers.Serializer):
    id = serializers.CharField(read_only=True)
    name = serializers.CharField()
    date_played = serializers.DateTimeField()
    winner = serializers.CharField()
    scores = serializers.CharField()
