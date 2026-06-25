from app.database.db import db
from app.models.base import BaseModel


class Competition(db.Model, BaseModel):

    __tablename__ = "competitions"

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

    country_id = db.Column(
        db.Integer,
        db.ForeignKey("countries.id")
    )

    name = db.Column(
        db.String(255),
        nullable=False
    )

    type = db.Column(
        db.String(50)
    )

    logo = db.Column(
        db.Text
    )

    seasons = db.relationship(
        "Season",
        backref="competition",
        lazy=True,
        cascade="all, delete-orphan"
    )