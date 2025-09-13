from flask import Blueprint, render_template, request, redirect, url_for, session
from db_config import get_connection

admin_bp = Blueprint("admin", __name__)

@admin_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO admins (name, email, password) VALUES (%s, %s, %s)", (name, email, password))
        conn.commit()
        conn.close()
        return redirect(url_for("admin.login"))
    return render_template("register.html")

@admin_bp.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM admins WHERE email=%s AND password=%s", (email, password))
        admin = cursor.fetchone()
        conn.close()
        if admin:
            session["admin_id"] = admin["id"]
            session["admin_name"] = admin["name"]
            return redirect(url_for("admin.dashboard"))
        else:
            return "Invalid credentials"
    return render_template("login.html")

@admin_bp.route("/dashboard")
def dashboard():
    if "admin_id" not in session:
        return redirect(url_for("admin.login"))
    return render_template("dashboard.html", name=session["admin_name"])

@admin_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("admin.login"))