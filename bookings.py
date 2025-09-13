from flask import Blueprint, render_template, request, redirect, url_for, session
from db_config import get_connection
from datetime import datetime

bookings_bp = Blueprint("bookings", __name__)

@bookings_bp.route("/book_room", methods=["GET", "POST"])
def book_room():
    if "admin_id" not in session:
        return redirect(url_for("admin.login"))
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    if request.method == "POST":
        room_id = request.form["room_id"]
        customer_name = request.form["customer_name"]
        customer_contact = request.form["customer_contact"]
        check_in = request.form["check_in"]
        check_out = request.form["check_out"]
        d1 = datetime.strptime(check_in, "%Y-%m-%d")
        d2 = datetime.strptime(check_out, "%Y-%m-%d")
        num_days = (d2 - d1).days
        if num_days < 1:
            num_days = 1
        cursor.execute("SELECT price FROM rooms WHERE id=%s", (room_id,))
        price = cursor.fetchone()["price"]
        total_amount = price * num_days
        cursor.execute("INSERT INTO bookings (room_id, customer_name, customer_contact, check_in, check_out, total_amount) VALUES (%s, %s, %s, %s, %s, %s)",
                       (room_id, customer_name, customer_contact, check_in, check_out, total_amount))
        cursor.execute("UPDATE rooms SET status='Booked' WHERE id=%s", (room_id,))
        conn.commit()
        conn.close()
        return redirect(url_for("bookings.view_bookings"))
    cursor.execute("SELECT id, room_number FROM rooms WHERE status='Available'")
    rooms = cursor.fetchall()
    conn.close()
    return render_template("book_room.html", rooms=rooms)

@bookings_bp.route("/view_bookings")
def view_bookings():
    if "admin_id" not in session:
        return redirect(url_for("admin.login"))
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)  # <-- Use dictionary cursor
    cursor.execute("SELECT b.id, r.room_number, b.customer_name, b.customer_contact, b.check_in, b.check_out, b.total_amount FROM bookings b JOIN rooms r ON b.room_id = r.id")
    bookings = cursor.fetchall()
    conn.close()
    return render_template("view_bookings.html", bookings=bookings)