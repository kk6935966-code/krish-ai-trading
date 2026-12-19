from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    return "Krish AI Trading Server is Running!"

@app.route("/callback")
def callback():
    return "Angel One callback received successfully."

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
