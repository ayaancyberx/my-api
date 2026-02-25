from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/")
def home():
    return "API Working ✅"

@app.route("/lookup")
def lookup():
    number = request.args.get("number")

    if not number or len(number) != 10 or not number.isdigit():
        return jsonify({"error": "Invalid number"})

    return jsonify({
        "number": number,
        "status": "Valid format",
        "country": "India"
    })

if __name__ == "__main__":
    app.run()
