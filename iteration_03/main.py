from flask import Flask, request, jsonify
import requests


app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Anime Quotes</h1><p>Try <code>/api/random</code></p>"

@app.route("/api/random")
def random_quote():
    # Animechan: https://api.animechan.io/v1/quotes/random
    try:
        r = requests.get("https://api.animechan.io/v1/quotes/random", timeout=10)
        r.raise_for_status()
        data = r.json()
        # Some responses are wrapped as {"data": {...}}
        if isinstance(data, dict) and "data" in data:
            data = data["data"]
        return jsonify(data)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
