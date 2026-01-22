from flask import Flask, render_template, request
import re

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/signup")
def signup():
    return render_template("signup.html")


@app.route("/about/")
@app.route("/about/<name>")
def about(name=None):
    return render_template("about.html", name=name)


@app.route("/thank_you")
def thank_you():
    email = request.args.get("email")
    password = request.args.get("password")

    def conditions(word):
        point = 0
        if re.search(r"[a-z]", word):
            point += 1

        if re.search(r"[A-Z]", word):
            point += 1

        if word[-1].isdigit():
            point += 1

        return point

    return render_template("thank_you.html", password=conditions(password), email=email)


@app.errorhandler(404)
def error(e):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(port=3000, debug=True)
