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

    if 'order' in db.get_tables():
        columns = [column.name for column in db.get_columns('order')]

        if 'duration' not in columns:
            db.execute_sql(
                'ALTER TABLE "order" ADD COLUMN duration INTEGER NOT NULL DEFAULT 0'
            )

    db.close()