"""Flask routes for the CRYPTGUARD web interface."""
from flask import Blueprint, current_app, jsonify, render_template, request
from .password_utils import check_password_strength, generate_password

main = Blueprint("main", __name__)


@main.get("/")
def home():
    return render_template("index.html")


@main.post("/api/check")
def check_password():
    data = request.get_json(silent=True) or {}
    password = data.get("password", "")
    if not isinstance(password, str):
        return jsonify({"error": "Password must be text."}), 400
    if len(password) > 1024:
        return jsonify({"error": "Please enter a password under 1,024 characters."}), 400

    result = check_password_strength(password)
    response = jsonify(result)
    response.headers["Cache-Control"] = "no-store"
    return response


@main.post("/api/generate")
def create_password():
    data = request.get_json(silent=True) or {}
    try:
        length = int(data.get("length", 16))
        result = generate_password(
            length=length,
            use_uppercase=bool(data.get("uppercase", True)),
            use_lowercase=bool(data.get("lowercase", True)),
            use_numbers=bool(data.get("numbers", True)),
            use_symbols=bool(data.get("symbols", True)),
            exclude_confusing=bool(data.get("exclude_confusing", False)),
        )
    except (TypeError, ValueError) as exc:
        return jsonify({"error": str(exc)}), 400

    response = jsonify({"password": result})
    response.headers["Cache-Control"] = "no-store"
    return response
