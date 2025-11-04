from flask import Flask, request, jsonify
import requests

app=Flask(__name__)

@app.route("/")
def home():
    return "<h1>Welcome to My Flask API App!</h1>"

if __name__=="__main__":
    app.run(debug=True)
