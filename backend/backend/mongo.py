# backend/mongo.py
from mongoengine import connect

connect(
    db='board_game_logger',
    host='localhost',
    port=27017
)
