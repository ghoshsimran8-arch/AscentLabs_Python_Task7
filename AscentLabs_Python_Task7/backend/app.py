"""Run the CRYPTGUARD Flask web application."""
from pathlib import Path
from flask import Flask
from .routes import main

ROOT = Path(__file__).resolve().parent.parent
FRONTEND = ROOT / "frontend"

app = Flask(
    __name__,
    template_folder=str(FRONTEND / "templates"),
    static_folder=str(FRONTEND / "static"),
    static_url_path="/static",
)
app.config.update(
    SECRET_KEY="local-development-key-change-before-deployment",
    MAX_CONTENT_LENGTH=16 * 1024,
    JSON_SORT_KEYS=False,
)
app.register_blueprint(main)


@app.after_request
def security_headers(response):
    response.headers.setdefault("X-Content-Type-Options", "nosniff")
    response.headers.setdefault("X-Frame-Options", "DENY")
    response.headers.setdefault("Referrer-Policy", "no-referrer")
    response.headers.setdefault("Cache-Control", "no-store")
    return response


if __name__ == "__main__":
    # For public deployment, use a production WSGI server and HTTPS.
    app.run(host="127.0.0.1", port=5000, debug=False)
