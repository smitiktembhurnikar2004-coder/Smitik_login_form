# from flask import Flask, render_template

# app = Flask(__name__)

# # @app.route("/")
# # def home():
# #     return render_template("form.html")
# @app.route("/", methods=["GET", "POST"])
# def home():
#     return render_template("form.html")

# if __name__ == "__main__":
#     app.run(debug=True)

# from flask import Flask, render_template, request

# app = Flask(__name__)

# @app.route("/", methods=["GET", "POST"])
# def home():
#     if request.method == "POST":
#         return "Login Successful!"

#     return render_template("form.html")

# if __name__ == "__main__":
#     app.run(debug=True)

# from flask import Flask, render_template, request

# app = Flask(__name__)

# @app.route("/", methods=["GET", "POST"])
# def home():
#     if request.method == "POST":
#         name = request.form["name"]
#         email = request.form["email"]
#         password = request.form["password"]

#         print("Name:", name)
#         print("Email:", email)
#         print("Password received")

#         return "Data Received Successfully!"

#     return render_template("form.html")

# if __name__ == "__main__":
#     app.run(debug=True)

from flask import Flask, render_template, request
import requests

app = Flask(__name__)

GOOGLE_SCRIPT_URL = "https://script.google.com/macros/s/AKfycbzKdnjKPv8KUY9H9AMen5pbbs8kkkFvYQsWq1P5leUB2bIVRy4oE-26bss6ob2zGc_nig/exec"

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        data = {
            "name": name,
            "email": email,
            "password": password
        }

        requests.post(GOOGLE_SCRIPT_URL, json=data)

        return "Login Successful!"

    return render_template("form.html")

if __name__ == "__main__":
    app.run(debug=True)