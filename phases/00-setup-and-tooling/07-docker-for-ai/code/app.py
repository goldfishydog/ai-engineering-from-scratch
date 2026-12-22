
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "AI Engineering API is running!",
        "status": "success"
    })

@app.route("/predict")
def predict():
    return jsonify({
        "prediction": 1,
        "model": "demo-model"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
