# Tax brackets:
# First $27,500 is taxed at 5%. Income from $27,500 to $58,300 is taxed at 10%. Income above $58,300 is taxed at 15%

from flask import Flask, render_template, request

app = Flask(__name__)
print("My tax calculator is starting!")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/calculate", methods=["POST"])
def calculate():
    income = float(request.form["income"])

    if income < 0:
        return render_template("result.html", error="Income cannot be negative.")

    if income <= 27500:
        tax = income * 0.05

    elif income <= 58300:
        tax = (27500 * 0.05) + ((income - 27500) * 0.10)

    else:
        tax = (27500 * 0.05) + (30800 * 0.10) + ((income - 58300) * 0.15)

    return render_template(
        "result.html",
        income=income,
        tax=tax
    )


if __name__ == "__main__":
    app.run(debug=True)
