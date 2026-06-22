from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/simulate", methods=["GET", "POST"])
def simulate():
    if request.method == "GET":
        return jsonify({"message": "GET request received. Use POST with JSON data for simulation."}), 200
    elif request.method == "POST":
        data = request.get_json()
        if not data:
            return jsonify({"error": "No JSON payload received"}), 400
        print(" Received payload:", data)
        return jsonify({"message": "Simulated successfully", "data": data}), 200

if __name__ == "__main__":
    app.run(port=5000, debug=True)
