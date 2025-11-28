from flask import Flask, request, jsonify, send_from_directory
from optimizer import solve_optimization

app = Flask(__name__, static_folder="frontend")

@app.route("/")
def index():
    return send_from_directory("frontend", "index.html")

@app.route("/optimize", methods=["POST"])
def optimize():
    data = request.json
    result = solve_optimization(data)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
