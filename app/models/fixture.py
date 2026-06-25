from app.database.db import db
from app.models.base import BaseModel


class Fixture(db.Model, BaseModel):

    __tablename__ = "fixtures"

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

    season_id = db.Column(
        db.Integer,
        db.ForeignKey("seasons.id"),
        nullable=False
    )

    home_team_id = db.Column(
        db.Integer,
        db.ForeignKey("teams.id"),
        nullable=False
    )

    away_team_id = db.Column(
        db.Integer,
        db.ForeignKey("teams.id"),
        nullable=False
    )

    referee = db.Column(
        db.String(255)
    )

    venue = db.Column(
        db.String(255)
    )

    date = db.Column(
        db.DateTime
    )

    status = db.Column(
        db.String(100)
    )