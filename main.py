from flask import Flask, render_template, request, redirect
import numpy as np
import matplotlib.pyplot as plt
import os

app = Flask(__name__)

# =========================
# CLASSMATE SECTION
# =========================

class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduce(self):
        return f"Hi! I am {self.name} from {self.section}. My favorite subject is {self.favorite_subject}."

classmates = [
    Classmate("Kristine", "Emerald", "Math"),
    Classmate("Jean", "Amethyst", "Science"),
    Classmate("Henriette", "Emerald", "English"),
    Classmate("Jubilee", "Topaz", "Math"),
    Classmate("Vivian", "Ruby", "History"),
]

# =========================
# ATTENDANCE GRAPH SECTION
# =========================

days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

def display_graph(absences):
    plt.figure(figsize=(8,5))
    plt.bar(days, absences, color="skyblue")
    plt.title("Weekly Attendance Tracker")
    plt.xlabel("Days")
    plt.ylabel("Absences")
    plt.ylim(0, max(absences) + 2)

    os.makedirs("static", exist_ok=True)
    plt.savefig("static/plot.png")
    plt.close()

# =========================
# HOME PAGE
# =========================

@app.route("/")
def home():
    return render_template("index.html")

# =========================
# CLASS PAGE
# =========================

@app.route("/class", methods=["GET", "POST"])
def classmates_page():

    if request.method == "POST":

        name = request.form.get("name")
        section = request.form.get("section")
        subject = request.form.get("subject")

        classmates.append(Classmate(name, section, subject))

        return redirect("/class")

    return render_template("class.html", classmates=classmates)

# =========================
# TRACKER PAGE
# =========================

@app.route("/tracker", methods=["GET", "POST"])
def tracker():

    if request.method == "POST":

        absences = [
            int(request.form["mon"]),
            int(request.form["tue"]),
            int(request.form["wed"]),
            int(request.form["thu"]),
            int(request.form["fri"]),
        ]

        absences_np = np.array(absences)

        display_graph(absences_np)

        return render_template("tracker.html", plot=True)

    return render_template("tracker.html", plot=False)

# =========================
# RUN APP
# =========================

if __name__ == "__main__":
    app.run(debug=True)