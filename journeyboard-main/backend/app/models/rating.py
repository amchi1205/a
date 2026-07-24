from sqlalchemy.orm import validates

from app.extensions import db


class Rating(db.Model):
    """A user's one-to-five rating of an experience."""

    __tablename__ = "ratings"
    __table_args__ = (
        db.UniqueConstraint(
            "user_id", "experience_id", name="uq_rating_user_experience"
        ),
        db.CheckConstraint("rating BETWEEN 1 AND 5", name="ck_rating_range"),
    )

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    experience_id = db.Column(
        db.Integer,
        db.ForeignKey("experiences.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    rating = db.Column(db.Integer, nullable=False)
    created_at = db.Column(
        db.DateTime(timezone=True), nullable=False, server_default=db.func.now()
    )
    updated_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        server_default=db.func.now(),
        onupdate=db.func.now(),
    )

    user = db.relationship("User", back_populates="ratings")
    experience = db.relationship("Experience", back_populates="ratings")

    @validates("rating")
    def validate_rating(self, _key, value):
        if not 1 <= value <= 5:
            raise ValueError("rating must be between 1 and 5")
        return value

    def __repr__(self):
        return f"<Rating user={self.user_id} experience={self.experience_id}>"
