import json
import os
from dotenv import load_dotenv
from flask import Blueprint, render_template, request, redirect, url_for, abort
from openai import OpenAI
from app import db
from app.models import Thought

main_bp = Blueprint("main", __name__)

load_dotenv()

client = OpenAI(
    api_key=os.environ.get("API_KEY"),
    base_url="https://api.deepseek.com",
)

SYSTEM_PROMPT = """
You are a thought analyzer that has read the book 'Feeling Good' by David Burns.
You classify distorted thoughts according to the ten cognitive distortions
mentioned by the book 'Feeling Good' by David Burns and return a JSON object.

Example Input: I'm a fuckup, I always mess things up.

Example Output:
{'cognitive_distortions': ['Overgeneralization','Disqualifying the Positive','Personalization'], 'rational_response': 'No you do get lucky at life, you just don't remember it. Your life is not particularly bad.'}
"""


def analyze_thought(text):
    response = client.chat.completions.create(
        model="deepseek-v4-flash",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": text},
        ],
        stream=False,
        reasoning_effort="high",
        extra_body={"thinking": {"type": "enabled"}},
        response_format={"type": "json_object"},
    )
    result = json.loads(response.choices[0].message.content)
    return result.get("cognitive_distortions", []), result.get("rational_response", "")


@main_bp.route("/")
def index():
    thoughts = Thought.query.order_by(Thought.updated_at.desc()).all()
    return render_template("index.html", thoughts=thoughts)


@main_bp.route("/thoughts/new")
def new():
    return render_template("new.html")


@main_bp.route("/thoughts", methods=["POST"])
def create():
    text = request.form.get("automatic_thought", "").strip()
    if not text:
        return redirect(url_for("main.new"))

    try:
        distortions, rational = analyze_thought(text)
    except Exception:
        distortions, rational = [], "Analysis failed. Please try again later."

    thought = Thought(automatic_thought=text)
    thought.set_distortions(distortions)
    thought.rational_response = rational
    db.session.add(thought)
    db.session.commit()
    return redirect(url_for("main.index"))


@main_bp.route("/thoughts/<int:id>")
def show(id):
    thought = db.session.get(Thought, id)
    if thought is None:
        abort(404)
    return render_template("show.html", thought=thought)


@main_bp.route("/thoughts/<int:id>/edit")
def edit(id):
    thought = db.session.get(Thought, id)
    if thought is None:
        abort(404)
    return render_template("edit.html", thought=thought)


@main_bp.route("/thoughts/<int:id>/edit", methods=["POST"])
def update(id):
    thought = db.session.get(Thought, id)
    if thought is None:
        abort(404)
    thought.automatic_thought = request.form.get("automatic_thought", "")
    thought.rational_response = request.form.get("rational_response", "")
    raw = request.form.get("cognitive_distortions", "")
    thought.set_distortions([d.strip() for d in raw.split(",") if d.strip()])
    db.session.commit()
    return redirect(url_for("main.show", id=thought.id))


@main_bp.route("/thoughts/<int:id>/delete", methods=["POST"])
def delete(id):
    thought = db.session.get(Thought, id)
    if thought is None:
        abort(404)
    db.session.delete(thought)
    db.session.commit()
    return redirect(url_for("main.index"))


@main_bp.route("/thoughts/<int:id>/reanalyze", methods=["POST"])
def reanalyze(id):
    thought = db.session.get(Thought, id)
    if thought is None:
        abort(404)
    try:
        distortions, rational = analyze_thought(thought.automatic_thought)
    except Exception:
        distortions, rational = [], "Analysis failed. Please try again later."
    thought.set_distortions(distortions)
    thought.rational_response = rational
    db.session.commit()
    return redirect(url_for("main.show", id=thought.id))
