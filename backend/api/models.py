# backend/api/models.py
from mongoengine import Document, StringField, IntField, DateTimeField
import datetime

class Player(Document):
    name = StringField(required=True)
    games_won = IntField(default=0)
    games_played = IntField(default=0)

class Game(Document):
    name = StringField(required=True)
    date_played = DateTimeField(default=datetime.datetime.utcnow)
    winner = StringField()
    scores = StringField()  # You could make this a JSONField
