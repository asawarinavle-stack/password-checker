from flask import Flask, request
from password_checker import password_strength

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    result = ""

    if request.method == "POST":
        password = request.form["password"]
        result = password_strength(password)

    return f"""
    <h1>Password Strength Checker</h1>

    <form method="POST">
        <input type="password" name="password" placeholder="Enter Password">
        <button type="submit">Check</button>
    </form>

    <h2>{result}</h2>
    """


if __name__ == "__main__":
    app.run(debug=True)
