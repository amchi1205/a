import os

"""
Author: Lam Phung
Function: General configuration for DB, Google Maps, etc.
"""


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key")

    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "sqlite:///travel_planner.db"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
