from flask import Flask, jsonify
import time

app = Flask(__name__)


@app.route("/health", methods=["GET"])
def healthy():
    return jsonify({"status": "healthy"}), 200


@app.route("/health/fail", methods=["GET"])
def unhealthy():
    # return jsonify({"status": "ok"}), 200
    return jsonify({"status": "unhealthy"}), 500


@app.route("/health/slow", methods=["GET"])
def slow_response():
    time.sleep(5)
    return jsonify({"status": "slow"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
