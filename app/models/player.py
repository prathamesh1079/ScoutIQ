from app.database.db import db
from app.models.base import BaseModel


class Player(db.Model, BaseModel):

    __tablename__ = "players"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    api_id = db.Column(
        db.Integer,
        unique=True,
        nullable=False,
        index=True
    )

    firstname = db.Column(db.String(255))
    lastname = db.Column(db.String(255))

    age = db.Column(db.Integer)

    birth_date = db.Column(db.String(20))
    birth_place = db.Column(db.String(255))
    birth_country = db.Column(db.String(255))

    nationality = db.Column(db.String(100))

    height = db.Column(db.String(20))
    weight = db.Column(db.String(20))

    injured = db.Column(
        db.Boolean,
        default=False
    )

    photo = db.Column(db.Text)

    statistics = db.relationship(
        "PlayerStatistic",
        backref="player",
        lazy=True,
        cascade="all, delete-orphan"
    )