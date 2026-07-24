from app import create_app

"""
Author: Lam Phung
Function: Creates Flask app
"""

app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
