from flask import Flask, render_template, request
import random

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def main():
    lvl = 0
    target=0
    if request.method=="POST":
        lvl = request.form.get("result", type=int)
        target = request.form.get("target_lvl", type=int)
    lvl = lvl**2 + (6*lvl)
    target = target**2 + (6*target)
    return render_template("calc.html", result=lvl, target_lvl=target)
app.run(debug=True)
