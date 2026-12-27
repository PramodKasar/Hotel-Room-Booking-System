# 🏨 Hotel Room Booking System

A web application for hotel administrators to manage rooms and record customer bookings, built with Flask and MySQL.

## Features

- Admin registration, login and logout
- Add rooms with a room number, type and daily price
- View all rooms and their status
- Book an available room for a customer
- Automatic bill calculation from the daily price and length of stay
- View all bookings

## Tech stack

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) ![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white) ![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white) ![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)

| Layer | Technology |
|---|---|
| Backend | Python, Flask (Blueprints) |
| Database | MySQL, mysql-connector-python |
| Frontend | HTML, Jinja templates |

## Project structure

```
├── app.py          # Application entry point
├── admin.py        # Registration, login and dashboard
├── rooms.py        # Room management
├── bookings.py     # Bookings and billing
├── db_config.py    # MySQL connection settings
└── templates/      # HTML pages
```

## Getting started

### Prerequisites

- Python 3
- MySQL Server
- Git

### 1. Install

```bash
git clone https://github.com/PramodKasar/Hotel-Room-Booking-System.git
cd Hotel-Room-Booking-System

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install flask mysql-connector-python
```

### 2. Create the database

Run this in MySQL:

```sql
CREATE DATABASE hotel_db;
USE hotel_db;

CREATE TABLE admins (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  email VARCHAR(150) NOT NULL UNIQUE,
  password VARCHAR(255) NOT NULL
);

CREATE TABLE rooms (
  id INT AUTO_INCREMENT PRIMARY KEY,
  room_number VARCHAR(20) NOT NULL UNIQUE,
  type VARCHAR(50) NOT NULL,
  price DECIMAL(10,2) NOT NULL,
  status VARCHAR(20) NOT NULL DEFAULT 'Available'
);

CREATE TABLE bookings (
  id INT AUTO_INCREMENT PRIMARY KEY,
  room_id INT NOT NULL,
  customer_name VARCHAR(100) NOT NULL,
  customer_contact VARCHAR(50) NOT NULL,
  check_in DATE NOT NULL,
  check_out DATE NOT NULL,
  total_amount DECIMAL(10,2) NOT NULL,
  FOREIGN KEY (room_id) REFERENCES rooms(id)
);
```

### 3. Configure the connection

Edit `db_config.py` with your own MySQL host, username and password. Do not commit real credentials.

### 4. Run

```bash
python app.py
```

Open `http://127.0.0.1:5000`.

## Usage

1. Register an admin account and log in.
2. Add rooms.
3. Choose **Book Room** and enter the customer details and dates.
4. Check the total under **View Bookings**.

**Billing:** total = price per day × number of nights, with a minimum of one night.

## Routes

| Route | Purpose |
|---|---|
| `/` | Admin login |
| `/register` | Create an admin account |
| `/dashboard` | Admin menu |
| `/add_room`, `/view_rooms` | Manage rooms |
| `/book_room`, `/view_bookings` | Manage bookings |
| `/logout` | Log out |

## Limitations

This is a learning project and is not ready for public deployment.

- Admin passwords are stored as plain text.
- Anyone can register as an admin.
- There is no checkout, so booked rooms do not become available again.
- Check-out dates earlier than check-in dates are accepted and billed as one night.
- Room editing is not yet connected.

## Author

Created by [Pramod Kasar](https://github.com/PramodKasar).
