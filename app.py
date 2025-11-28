from flask import Flask, request
from math import gcd

app = Flask(__name__)

def lcm(a, b):
    return abs(a * b) // gcd(a, b) if a and b else 0

@app.get("/akbotamaratovamaratkizy_gmail_com")
def compute_lcm():
    x = request.args.get("x")
    y = request.args.get("y")

    if x is None or y is None:
        return "NaN"

    if not x.isdigit() or not y.isdigit():
        return "NaN"

    x = int(x)
    y = int(y)

    return str(lcm(x, y))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
