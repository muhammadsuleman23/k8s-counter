from flask import Flask
import requests
import socket

app = Flask(__name__)

@app.route("/")
def home():
    visits = requests.get("http://api:5000/count").json()["visits"]
    return f"<h1>Visits: {visits}</h1><p>Server: {socket.gethostname()}</p>"

app.run(host="0.0.0.0", port=5000)