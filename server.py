from flask import Flask, request, jsonify

app = Flask(__name__)

propostas = [] 

@app.route("/propostas", methods=["GET"])
def get_propostas():
    return jsonify(propostas)

@app.route("/propostas", methods=["POST"])
def add_proposta():
    nova = request.json
    propostas.append(nova)
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(port=5000)
