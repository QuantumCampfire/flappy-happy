"""Flappy Happy -- Flask wrapper around the boid flight simulator.

The simulation itself (physics, rendering, UI wiring) lives entirely in
static/js/game.js and is untouched by anything on this side -- this file's
only job is to serve the page and give the project a real backend seam to
grow into later (save/load flights server-side, community-voted "god mode"
presets, etc.).
"""

from flask import Flask, render_template


def create_app() -> Flask:
    app = Flask(__name__)

    @app.route("/")
    def index():
        return render_template("index.html")

    @app.route("/health")
    def health():
        return {"status": "ok"}, 200

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
