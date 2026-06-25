from app.database.db import db
from app.models.base import BaseModel


class Team(db.Model, BaseModel):

    __tablename__ = "teams"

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

    code = db.Column(
        db.String(20)
    )

    founded = db.Column(
        db.Integer
    )

    national = db.Column(
        db.Boolean,
        default=False
    )

    logo = db.Column(
        db.Text
    )