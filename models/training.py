from peewee import Model, ForeignKeyField, DateTimeField
from .db import db
from .body_part import BodyPart
from .duration import Duration

class Training(Model):
    body_part = ForeignKeyField(BodyPart, backref='trainings')
    duration = ForeignKeyField(Duration, backref='trainings')
    training_date = DateTimeField()

    class Meta:
        database = db