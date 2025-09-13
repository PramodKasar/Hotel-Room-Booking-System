from flask import Blueprint, render_template, request, redirect, url_for, session
from db_config import get_connection

rooms_bp = Blueprint("rooms", __name__)

@rooms_bp.route("/add_room", methods=["GET", "POST"])
def add_room():
    if "admin_id" not in session:
        return redirect(url_for("admin.login"))
    if request.method == "POST":
        room_number = request.form["room_number"]
        room_type = request.form["room_type"]
        price = request.form["price"]
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO rooms (room_number, type, price, status) VALUES (%s, %s, %s, %s)",
                       (room_number, room_type, price, "Available"))
        conn.commit()
        conn.close()
        return redirect(url_for("rooms.view_rooms"))
    return render_template("add_room.html")

@rooms_bp.route("/view_rooms")
def view_rooms():
    if "admin_id" not in session:
        return redirect(url_for("admin.login"))
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, room_number, type, price, status FROM rooms")
    rooms = cursor.fetchall()
    conn.close()
    return render_template("view_rooms.html", rooms=rooms)