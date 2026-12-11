from flask import Flask, render_template, request

from calculator import calculate

app = Flask(__name__, template_folder="templates")


@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        gender = request.form.get("gender")
        height = request.form.get("height", type=float)
        weight = request.form.get("weight", type=float)
        age = request.form.get("age", type=int)
        activity = request.form.get("activity")

        result = calculate(gender, height, weight, age, activity)

    return render_template("index.html", result=result)


@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404


@app.errorhandler(500)
def internal_server_error(error):
    return render_template("500.html"), 500


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=8000)
