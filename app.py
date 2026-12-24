
import sqlite3
from pathlib import Path

from flask import Flask, render_template, jsonify
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

# DATABASE LOCATION
DB_PATH = Path(app.config["DATABASE"])

if not DB_PATH.is_absolute():
    DB_PATH = Path(app.root_path) / DB_PATH


# READ SCHEMES FROM DATABASE
def get_schemes():
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row

        cursor = conn.cursor()

        cursor.execute("""
            SELECT *
            FROM scheme_catalog
            ORDER BY scheme_name
        """)

        schemes = [dict(row) for row in cursor.fetchall()]

        conn.close()

        return schemes, None

    except sqlite3.Error as error:
        return [], str(error)


# HOME PAGE
@app.route("/")
def home():
    return render_template("index.html")


# FEATURES PAGE
@app.route("/features")
def features():
    return render_template("features.html")


# SCHEMES PAGE
@app.route("/schemes")
def schemes():
    scheme_data, error = get_schemes()

    return render_template(
        "schemes.html",
        schemes=scheme_data,
        db_error=error
    )


# ELIGIBILITY PAGE
@app.route("/eligibility")
def eligibility():
    return render_template("eligibility.html")


# ABOUT PAGE
@app.route("/about")
def about():
    return render_template("about.html")


# DATABASE STATUS
@app.route("/health")
def health():
    scheme_data, error = get_schemes()

    return jsonify({
        "status": "success" if error is None else "error",
        "database": str(DB_PATH),
        "total_schemes": len(scheme_data),
        "error": error
    })


if __name__ == "__main__":
    app.run(debug=True)
