"""
app.py - Main Flask Application for AI Pulse

Provides a lightweight, zero-dependency newsletter generator tailored
for engineering students across 5 key technical domains.
"""

from flask import Flask, render_template, request
from mock_data import ARTICLES, TRUSTED_SOURCES

app = Flask(__name__)

# Valid technical fields supported by AI Pulse
VALID_FIELDS = ["AI/ML", "Web Dev", "Cybersecurity", "Data Science", "General Tech"]


@app.route("/", methods=["GET"])
def index():
    """
    Landing page with a mobile-first field preference selector.
    """
    return render_template("index.html", trusted_sources=TRUSTED_SOURCES, fields=VALID_FIELDS)


@app.route("/newsletter", methods=["GET", "POST"])
def newsletter():
    """
    Renders filtered articles in an Inshorts-style vertical card feed based
    on the user's selected technical field.
    """
    # Accept field from either form POST or URL query param (GET)
    if request.method == "POST":
        selected_field = request.form.get("field", "AI/ML").strip()
    else:
        selected_field = request.args.get("field", "AI/ML").strip()

    # Fallback to default if field is empty or unrecognized
    if not selected_field or selected_field not in VALID_FIELDS:
        selected_field = "AI/ML"

    # Filter articles matching the chosen field
    filtered_articles = [
        article for article in ARTICLES
        if article.get("field", "").lower() == selected_field.lower()
    ]

    return render_template(
        "newsletter.html",
        selected_field=selected_field,
        articles=filtered_articles,
        trusted_sources=TRUSTED_SOURCES
    )


if __name__ == "__main__":
    print("==================================================")
    print("🚀 AI Pulse Web App is running!")
    print("📡 Local URL: http://127.0.0.1:5000")
    print("==================================================")
    app.run(debug=True, host="127.0.0.1", port=5000)
