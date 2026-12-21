from flask import Flask, request, render_template_string
import sqlite3
import os

app = Flask(__name__)

DATABASE = "welfare.db"


# DATABASE SETUP
def initialize_database():

    conn = sqlite3.connect(DATABASE)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS schemes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            category TEXT,
            description TEXT,
            max_income INTEGER,
            min_age INTEGER,
            max_age INTEGER,
            student_only INTEGER
        )
    """)

    count = conn.execute(
        "SELECT COUNT(*) FROM schemes"
    ).fetchone()[0]

    if count == 0:

        demo_schemes = [
            (
                "Demo Student Scholarship",
                "Education",
                "Demonstration scholarship record",
                200000, 16, 30, 1
            ),
            (
                "Demo Financial Assistance",
                "Financial Support",
                "Demonstration financial assistance record",
                150000, 18, 60, 0
            ),
            (
                "Demo Skill Development",
                "Employment",
                "Demonstration skill development record",
                300000, 18, 35, 0
            )
        ]

        conn.executemany("""
            INSERT INTO schemes
            (name, category, description,
             max_income, min_age, max_age, student_only)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, demo_schemes)

    conn.commit()
    conn.close()


# WEBSITE DESIGN
HTML = """
<!DOCTYPE html>
<html>
<head>

<title>WelfareGuide AI</title>

<style>

body {
    margin: 0;
    font-family: Arial;
    background: #f1f5f9;
    color: #222;
}

header {
    background: #123d75;
    color: white;
    padding: 25px;
    text-align: center;
}

nav {
    background: #092c56;
    padding: 15px;
    text-align: center;
}

nav a {
    color: white;
    text-decoration: none;
    margin: 15px;
}

.container {
    max-width: 850px;
    margin: 35px auto;
    background: white;
    padding: 30px;
    border-radius: 12px;
}

input, select {
    width: 95%;
    padding: 12px;
    margin: 10px 0;
    border: 1px solid #ccc;
    border-radius: 5px;
}

button {
    background: #1769aa;
    color: white;
    padding: 12px 22px;
    border: none;
    border-radius: 5px;
    cursor: pointer;
}

button:hover {
    background: #092c56;
}

.card {
    background: #eef5ff;
    padding: 18px;
    margin: 15px 0;
    border-radius: 8px;
}

footer {
    text-align: center;
    padding: 20px;
}

</style>

</head>

<body>

<header>
    <h1>WelfareGuide AI</h1>
    <p>Intelligent Government Welfare Scheme Assistant</p>
</header>

<nav>
    <a href="/">Home</a>
    <a href="/schemes">Schemes</a>
    <a href="/eligibility">Eligibility</a>
</nav>

<div class="container">

<h2>Discover Government Welfare Schemes</h2>

<p>
Find potentially relevant welfare schemes
and understand their eligibility conditions.
</p>

<h3>Check Your Eligibility</h3>

<form action="/check" method="POST">

<label>Age</label>
<input type="number" name="age" min="1" max="120" required>

<label>Annual Family Income (₹)</label>
<input type="number" name="income" min="0" required>

<label>Education Status</label>

<select name="student">
<option value="1">Student</option>
<option value="0">Non-Student</option>
</select>

<button type="submit">Find Suitable Schemes</button>

</form>

</div>

<footer>
    <p>WelfareGuide AI | BCA AI & ML Research Project</p>
    <p>Demonstration version 1.0</p>
</footer>

</body>
</html>
"""


# HOME PAGE
@app.route("/")
def home():

    return render_template_string(HTML)


# SCHEME LIST
@app.route("/schemes")
def schemes():

    conn = sqlite3.connect(DATABASE)

    data = conn.execute(
        "SELECT name, category, description FROM schemes"
    ).fetchall()

    conn.close()

    return render_template_string("""
    <h1>Available Demo Schemes</h1>

    {% for scheme in schemes %}

    <div style="padding:15px;background:#eef5ff;margin:15px">
        <h3>{{ scheme[0] }}</h3>
        <p>Category: {{ scheme[1] }}</p>
        <p>{{ scheme[2] }}</p>
    </div>

    {% endfor %}

    <a href="/">Back Home</a>

    """, schemes=data)


# ELIGIBILITY PAGE
@app.route("/eligibility")
def eligibility():

    return render_template_string("""
    <h1>Eligibility Checker</h1>
    <p>Enter your information on the homepage.</p>
    <a href="/">Go Home</a>
    """)


# ELIGIBILITY CHECKING ENGINE
@app.route("/check", methods=["POST"])
def check():

    age = int(request.form["age"])
    income = int(request.form["income"])
    student = int(request.form["student"])

    conn = sqlite3.connect(DATABASE)

    schemes = conn.execute("""
        SELECT name, category, description,
        max_income, min_age, max_age, student_only
        FROM schemes
    """).fetchall()

    conn.close()

    results = []

    for scheme in schemes:

        name, category, description, max_income, min_age, max_age, student_only = scheme

        reasons = []

        if min_age <= age <= max_age:
            reasons.append("Age condition satisfied")

        if income <= max_income:
            reasons.append("Income condition satisfied")

        if student_only == 0 or student == 1:
            reasons.append("Education condition satisfied")

        if len(reasons) == 3:

            results.append({
                "name": name,
                "category": category,
                "reasons": reasons
            })

    return render_template_string("""
    <h1>Eligibility Results</h1>

    {% if results %}

        {% for item in results %}

        <div style="background:#e5f8e9;padding:20px;margin:15px">

            <h2>{{ item.name }}</h2>

            <p>{{ item.category }}</p>

            <h3>Matching Conditions</h3>

            {% for reason in item.reasons %}
                <p>✓ {{ reason }}</p>
            {% endfor %}

            <b>Potential Match - Verify official eligibility.</b>

        </div>

        {% endfor %}

    {% else %}

        <h3>No matching demo schemes found.</h3>

    {% endif %}

    <a href="/">Back Home</a>

    """, results=results)


# START APPLICATION
if __name__ == "__main__":

    initialize_database()

    print("WelfareGuide AI Started Successfully!")

    app.run(debug=True)
    