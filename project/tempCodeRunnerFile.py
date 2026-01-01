from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("login.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        return f"Username: {username}, Password: {password}"
    return "Akses langsung tidak diperbolehkan"

if __name__ == "__main__":
    app.run(debug=True)
