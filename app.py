
import json
import os
import random

from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # allow the journal app frontend to call this API

DATA_FILE = os.path.join(os.path.dirname(__file__), "prompts.json")


def load_prompts():
    """Read the prompt list from prompts.json."""
    with open(DATA_FILE, "r") as prompts_file:
        return json.load(prompts_file)["prompts"]


@app.route("/prompts", methods=["GET"])
def get_prompts():
    return jsonify(load_prompts())


@app.route("/prompts/random", methods=["GET"])
def get_random_prompt():
    prompts = load_prompts()
    exclude_id = request.args.get("exclude")

    # When rerolling, avoid immediately repeating the prompt
    candidates = [p for p in prompts if p["id"] != exclude_id] if exclude_id else prompts
    if not candidates:
        candidates = prompts

    return jsonify(random.choice(candidates))


if __name__ == "__main__":
    app.run(port=5004, debug=True)
