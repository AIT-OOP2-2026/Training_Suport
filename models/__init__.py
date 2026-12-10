from peewee import SqliteDatabase
from .db import db
from .body_part import BodyPart
from .duration import Duration
from .training import Training

MODELS = [
    BodyPart,
    Duration,
    Training,
]

def initialize_database():
    db.connect()
    db.create_tables(MODELS, safe=True)
    db.close()