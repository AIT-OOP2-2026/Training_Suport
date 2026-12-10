from peewee import Model, CharField
from .db import db

class BodyPart(Model):
    name = CharField()

    class Meta:
        database = db