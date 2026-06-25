from app.database.db import db
from app.models.base import BaseModel


class PlayerStatistic(db.Model, BaseModel):

    __tablename__ = "player_statistics"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    player_id = db.Column(
        db.Integer,
        db.ForeignKey("players.id"),
        nullable=False
    )

    team_id = db.Column(
        db.Integer,
        db.ForeignKey("teams.id"),
        nullable=False
    )

    season_id = db.Column(
        db.Integer,
        db.ForeignKey("seasons.id"),
        nullable=False
    )

    appearances = db.Column(
        db.Integer,
        default=0
    )

    minutes = db.Column(
        db.Integer,
        default=0
    )

    goals = db.Column(
        db.Integer,
        default=0
    )

    assists = db.Column(
        db.Integer,
        default=0
    )

    shots = db.Column(
        db.Integer,
        default=0
    )

    passes = db.Column(
        db.Integer,
        default=0
    )

    rating = db.Column(
        db.Float
    )