from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def index():
    return jsonify(app="python", message="hello")


@app.get("/health")
def health():
    return jsonify(status="ok")
