from flask import Blueprint, jsonify

"""
Author: Lam Phung
Function: Initial testing file for backend "health"
"""


health_bp = Blueprint("health", __name__)


@health_bp.get("/health")
def health_check():
    return jsonify({
        "status": "ok",
        "message": "Travel Planner API is working"
    }), 200
