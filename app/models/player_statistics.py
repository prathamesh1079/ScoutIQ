from app.database.db import db
from app.models.base import BaseModel


class PlayerStatistic(db.Model, BaseModel):

    __tablename__ = "player_statistics"

    id = db.Column(db.Integer, primary_key=True)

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

    # General
    position = db.Column(db.String(30))

    appearances = db.Column(db.Integer, default=0)
    lineups = db.Column(db.Integer, default=0)
    minutes = db.Column(db.Integer, default=0)

    rating = db.Column(db.Float)

    # Goals
    goals = db.Column(db.Integer, default=0)
    assists = db.Column(db.Integer, default=0)

    # Shooting
    shots_total = db.Column(db.Integer, default=0)
    shots_on = db.Column(db.Integer, default=0)

    # Passing
    passes_total = db.Column(db.Integer, default=0)
    passes_key = db.Column(db.Integer, default=0)
    pass_accuracy = db.Column(db.Float)

    # Defending
    tackles = db.Column(db.Integer, default=0)
    blocks = db.Column(db.Integer, default=0)
    interceptions = db.Column(db.Integer, default=0)

    # Duels
    duels_total = db.Column(db.Integer, default=0)
    duels_won = db.Column(db.Integer, default=0)

    # Dribbling
    dribbles_attempts = db.Column(db.Integer, default=0)
    dribbles_success = db.Column(db.Integer, default=0)

    # Fouls
    fouls_drawn = db.Column(db.Integer, default=0)
    fouls_committed = db.Column(db.Integer, default=0)

    # Discipline
    yellow_cards = db.Column(db.Integer, default=0)
    red_cards = db.Column(db.Integer, default=0)