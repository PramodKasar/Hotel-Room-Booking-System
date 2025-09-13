from flask import Flask
from admin import admin_bp
from rooms import rooms_bp
from bookings import bookings_bp

app = Flask(__name__)
app.secret_key = "secret123"

# Register blueprints
app.register_blueprint(admin_bp)
app.register_blueprint(rooms_bp)
app.register_blueprint(bookings_bp)

if __name__ == "__main__":
    app.run(debug=True)