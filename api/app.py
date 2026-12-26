from flask import Flask
import redis

app = Flask(__name__)
db = redis.Redis(host="redis", port=6379)

@app.route("/count")
def count():
    return {"visits": db.incr("visits")}

app.run(host="0.0.0.0", port=5000)