from flask import Flask, request, jsonify
from chatbot import answer_query
from risk_report import generate_report

app = Flask(__name__)

@app.route("/ask", methods=["POST"])
def ask():
    query = request.json.get("query", "")
    return jsonify({"answer": answer_query(query)})

@app.route("/scan", methods=["GET"])
def scan():
    generate_report()
    return jsonify({"message": "Compliance scan complete. Report in data/compliance_report.csv"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
