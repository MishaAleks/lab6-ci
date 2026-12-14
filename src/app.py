from flask import Flask, jsonify, request

from src.calculator import add, div, mul

app = Flask(__name__)

OPERATIONS = {"add": add, "mul": mul, "div": div}


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.get("/calc/<op>")
def calc(op):
    if op not in OPERATIONS:
        return jsonify(error="unknown operation"), 404
    try:
        a = float(request.args["a"])
        b = float(request.args["b"])
    except (KeyError, ValueError):
        return jsonify(error="a and b must be numbers"), 400
    try:
        result = OPERATIONS[op](a, b)
    except ValueError as exc:
        return jsonify(error=str(exc)), 400
    return jsonify(result=result)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
