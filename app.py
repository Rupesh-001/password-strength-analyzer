from flask import Flask, render_template, request
import re
import hashlib
import os

app = Flask(__name__)

FILE = "passwords.txt"

if not os.path.exists(FILE):
    open(FILE, "w").close()


def password_strength(password):
    score = 0
    suggestions = []

    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add an uppercase letter.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add a lowercase letter.")

    if re.search(r"\d", password):
        score += 1
    else:
        suggestions.append("Add a number.")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        suggestions.append("Add a special character.")

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, suggestions


@app.route("/", methods=["GET", "POST"])
def home():
    strength = None
    suggestions = []
    message = None

    if request.method == "POST":
        password = request.form["password"]

        hashed_password = hashlib.sha256(
            password.encode()
        ).hexdigest()

        with open(FILE, "r") as f:
            old_passwords = f.read().splitlines()

        if hashed_password in old_passwords:
            message = "This password has already been used."
        else:
            strength, suggestions = password_strength(password)

            with open(FILE, "a") as f:
                f.write(hashed_password + "\n")

            message = "Password saved successfully."

    return render_template(
        "index.html",
        strength=strength,
        suggestions=suggestions,
        message=message
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)