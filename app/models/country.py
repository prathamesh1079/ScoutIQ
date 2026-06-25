from app.database.db import db
from app.models.base import BaseModel


class Country(db.Model, BaseModel):

    __tablename__ = "countries"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(100),
        unique=True,
        nullable=False,
        index=True
    )

    code = db.Column(
        db.String(10),
        index=True
    )

    flag = db.Column(
        db.Text
    )

    competitions = db.relationship(
        "Competition",
        backref="country",
        lazy=True
    )

    teams = db.relationship(
        "Team",
        backref="country",
        lazy=True
    )