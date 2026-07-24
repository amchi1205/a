from app.extensions import db


trip_experiences = db.Table(
    "trip_experiences",
    db.Column(
        "trip_id",
        db.Integer,
        db.ForeignKey("trips.id", ondelete="CASCADE"),
        primary_key=True,
    ),
    db.Column(
        "experience_id",
        db.Integer,
        db.ForeignKey("experiences.id", ondelete="CASCADE"),
        primary_key=True,
    ),
)


class Trip(db.Model):
    """A user-created collection of travel experiences."""

    __tablename__ = "trips"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    created_at = db.Column(
        db.DateTime(timezone=True), nullable=False, server_default=db.func.now()
    )
    updated_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        server_default=db.func.now(),
        onupdate=db.func.now(),
    )

    owner = db.relationship("User", back_populates="trips")
    experiences = db.relationship(
        "Experience",
        secondary=trip_experiences,
        back_populates="trips",
    )

    def __repr__(self):
        return f"<Trip {self.name!r}>"
