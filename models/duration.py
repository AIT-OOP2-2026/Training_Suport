from peewee import Model, IntegerField
from .db import db

class Duration(Model):
    hours = IntegerField()

    class Meta:
        database = db