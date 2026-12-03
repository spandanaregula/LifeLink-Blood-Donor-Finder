
from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import os
from pathlib import Path
from functools import wraps

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-secret-key")

DB_PATH = Path(__file__).with_name("blood_donor.db")

BLOOD_GROUPS = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]

ADMIN_EMAIL = os.environ.get("ADMIN_EMAIL", "admin@lifelink.com")
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "admin123")


# DATABASE CONNECTION

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


# CREATE DATABASE TABLES

def init_db():
    with get_db() as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS donors (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL UNIQUE,
                phone TEXT NOT NULL,
                blood_group TEXT NOT NULL,
                city TEXT NOT NULL,
                area TEXT,
                available INTEGER NOT NULL DEFAULT 1,
                consent INTEGER NOT NULL DEFAULT 0,
                FOREIGN KEY(user_id) REFERENCES users(id)
            )
        """)


# USER LOGIN REQUIRED

def login_required(view):

    @wraps(view)
    def wrapped(*args, **kwargs):

        if not session.get("user_id"):
            flash("Please log in to continue.", "warning")
            return redirect(url_for("login"))

        return view(*args, **kwargs)

    return wrapped


# ADMIN LOGIN REQUIRED

def admin_required(view):

    @wraps(view)
    def wrapped(*args, **kwargs):

        if not session.get("is_admin"):
            flash("Admin login required.", "warning")
            return redirect(url_for("admin_login"))

        return view(*args, **kwargs)

    return wrapped


# HOME PAGE

@app.route("/")
def home():

    with get_db() as conn:

        total = conn.execute(
            "SELECT COUNT(*) FROM donors WHERE available=1 AND consent=1"
        ).fetchone()[0]

        cities = conn.execute(
            "SELECT COUNT(DISTINCT city) FROM donors WHERE available=1 AND consent=1"
        ).fetchone()[0]

    return render_template(
        "index.html",
        total=total,
        cities=cities
    )


# USER REGISTRATION

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not name or not email or len(password) < 6:

            flash(
                "Enter all details. Password must contain at least 6 characters.",
                "danger"
            )

            return render_template("register.html")

        try:

            with get_db() as conn:

                conn.execute(
                    "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
                    (
                        name,
                        email,
                        generate_password_hash(password)
                    )
                )

            flash("Account created. Please log in.", "success")

            return redirect(url_for("login"))

        except sqlite3.IntegrityError:

            flash("This email is already registered.", "danger")

    return render_template("register.html")


# USER LOGIN

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        with get_db() as conn:

            user = conn.execute(
                "SELECT * FROM users WHERE email=?",
                (email,)
            ).fetchone()

        if user and check_password_hash(user["password"], password):

            session.clear()
            session["user_id"] = user["id"]
            session["name"] = user["name"]

            flash("Welcome back!", "success")

            return redirect(url_for("dashboard"))

        flash("Invalid email or password.", "danger")

    return render_template("login.html")


# USER LOGOUT

@app.route("/logout")
def logout():

    session.clear()

    flash("You have been logged out.", "success")

    return redirect(url_for("home"))


# USER DASHBOARD

@app.route("/dashboard")
@login_required
def dashboard():

    with get_db() as conn:

        donor = conn.execute(
            "SELECT * FROM donors WHERE user_id=?",
            (session["user_id"],)
        ).fetchone()

    return render_template(
        "dashboard.html",
        donor=donor,
        blood_groups=BLOOD_GROUPS
    )


# SAVE DONOR PROFILE

@app.route("/save-donor", methods=["POST"])
@login_required
def save_donor():

    phone = request.form.get("phone", "").strip()
    blood_group = request.form.get("blood_group", "")
    city = request.form.get("city", "").strip()
    area = request.form.get("area", "").strip()

    available = 1 if request.form.get("available") == "on" else 0
    consent = 1 if request.form.get("consent") == "on" else 0

    if not phone or blood_group not in BLOOD_GROUPS or not city or not consent:

        flash(
            "Enter valid details and agree to share your contact details.",
            "danger"
        )

        return redirect(url_for("dashboard"))

    with get_db() as conn:

        conn.execute("""
            INSERT INTO donors
            (user_id, phone, blood_group, city, area, available, consent)
            VALUES (?, ?, ?, ?, ?, ?, ?)

            ON CONFLICT(user_id) DO UPDATE SET
            phone=excluded.phone,
            blood_group=excluded.blood_group,
            city=excluded.city,
            area=excluded.area,
            available=excluded.available,
            consent=excluded.consent

        """, (
            session["user_id"],
            phone,
            blood_group,
            city,
            area,
            available,
            consent
        ))

    flash("Your donor profile has been saved.", "success")

    return redirect(url_for("dashboard"))


# FIND DONORS - BLOOD GROUP + CITY + NAME

@app.route("/find-donors")
@login_required
def find_donors():

    blood_group = request.args.get("blood_group", "").strip()
    city = request.args.get("city", "").strip()
    name = request.args.get("name", "").strip()

    query = """
        SELECT users.name,
               donors.phone,
               donors.blood_group,
               donors.city,
               donors.area

        FROM donors

        JOIN users ON users.id = donors.user_id

        WHERE donors.available = 1
        AND donors.consent = 1
    """

    params = []

    # BLOOD GROUP FILTER

    if blood_group in BLOOD_GROUPS:

        query += " AND donors.blood_group = ?"
        params.append(blood_group)

    # CITY FILTER

    if city:

        query += " AND donors.city LIKE ?"
        params.append("%" + city + "%")

    # DONOR NAME FILTER

    if name:

        query += " AND users.name LIKE ?"
        params.append("%" + name + "%")

    query += " ORDER BY donors.city, users.name"

    with get_db() as conn:

        donors = conn.execute(
            query,
            params
        ).fetchall()

    return render_template(
        "find_donors.html",
        donors=donors,
        blood_groups=BLOOD_GROUPS,
        selected_group=blood_group,
        selected_city=city,
        selected_name=name
    )


# ADMIN LOGIN

@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():

    if request.method == "POST":

        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        if email == ADMIN_EMAIL and password == ADMIN_PASSWORD:

            session.clear()
            session["is_admin"] = True

            flash("Admin login successful.", "success")

            return redirect(url_for("admin_dashboard"))

        flash("Invalid admin credentials.", "danger")

    return render_template("admin_login.html")


# ADMIN DASHBOARD

@app.route("/admin/dashboard")
@admin_required
def admin_dashboard():

    with get_db() as conn:

        total_donors = conn.execute(
            "SELECT COUNT(*) FROM donors"
        ).fetchone()[0]

        available_donors = conn.execute(
            "SELECT COUNT(*) FROM donors WHERE available=1 AND consent=1"
        ).fetchone()[0]

        total_users = conn.execute(
            "SELECT COUNT(*) FROM users"
        ).fetchone()[0]

        group_counts = conn.execute("""

            SELECT blood_group, COUNT(*) AS count

            FROM donors

            WHERE available=1 AND consent=1

            GROUP BY blood_group

        """).fetchall()

        donors = conn.execute("""

            SELECT donors.id,
                   users.name,
                   users.email,
                   donors.phone,
                   donors.blood_group,
                   donors.city,
                   donors.area,
                   donors.available

            FROM donors

            JOIN users ON users.id=donors.user_id

            ORDER BY donors.id DESC

        """).fetchall()

    return render_template(
        "admin.html",
        total_donors=total_donors,
        available_donors=available_donors,
        total_users=total_users,
        group_counts=group_counts,
        donors=donors
    )


# DELETE DONOR

@app.route("/admin/delete/<int:donor_id>", methods=["POST"])
@admin_required
def delete_donor(donor_id):

    with get_db() as conn:

        conn.execute(
            "DELETE FROM donors WHERE id=?",
            (donor_id,)
        )

    flash("Donor record deleted.", "success")

    return redirect(url_for("admin_dashboard"))


# ADMIN LOGOUT

@app.route("/admin/logout")
@admin_required
def admin_logout():

    session.clear()

    flash("Admin logged out.", "success")

    return redirect(url_for("home"))


# RUN APPLICATION

if __name__ == "__main__":

    init_db()

    app.run(debug=True)
