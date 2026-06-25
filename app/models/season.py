from app.database.db import db
from app.models.base import BaseModel


class Season(db.Model, BaseModel):

    __tablename__ = "seasons"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    competition_id = db.Column(
        db.Integer,
        db.ForeignKey("competitions.id"),
        nullable=False,
        index=True
    )

    year = db.Column(
        db.Integer,
        nullable=False,
        index=True
    )

    start_date = db.Column(
        db.String(20)
    )

    end_date = db.Column(
        db.String(20)
    )

    current = db.Column(
        db.Boolean,
        default=False
    )

    __table_args__ = (
        db.UniqueConstraint(
            "competition_id",
            "year",
            name="uq_competition_season"
        ),
    )