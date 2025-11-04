"""
Use a different API from https://github.com/public-apis/public-apis
Add multiple routes and use query parameters in your application
Utilize a form which will direct user to new route with information that was submitted by user.
Push to github and submit URL to repo into Canvas assignment
"""

from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Welcome to My Flask API App!</h1>"

@app.route("/get-fact")
def get_fact():
    response = requests.get("https://catfact.ninja/fact")
    data = response.json()
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)