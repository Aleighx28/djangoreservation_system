# Table Reservation System

A Django REST-style web application for managing restaurant table reservations. Customers can be registered, tables organized by category, reservations booked with validation, payments tracked, and all reservation changes logged for auditing.

## Features

- **Customer management** — Create, read, update, and delete customer records
- **Table categories & tables** — Organize tables by category with capacity and availability tracking
- **Reservations** — Book tables with date/time, guest count validation, and status tracking
- **Reservation statuses** — Configurable statuses (e.g. Pending, Confirmed, Cancelled)
- **Payments** — Record payment details linked to reservations
- **Audit logs** — Automatic logging of reservation create, update, and cancel actions
- **Django Admin** — Full admin interface for all models

## Tech Stack

| Component   | Technology        |
|-------------|-------------------|
| Framework   | Django 6.1        |
| Database    | SQLite (default)  |
| API format  | JSON responses    |

## Project Structure

```
table_reservation_system/
├── manage.py
├── requirements.txt
├── reservation_app/          # Main application
│   ├── models.py             # Data models
│   ├── views.py              # API views
│   ├── forms.py              # Form validation
│   ├── urls.py               # App URL routes
│   ├── admin.py              # Admin configuration
│   └── migrations/
└── table_reservation_system/ # Project settings
    ├── settings.py
    ├── urls.py
    └── wsgi.py
```

## Data Models

| Model              | Description                                      |
|--------------------|--------------------------------------------------|
| `Customer`         | Guest information (name, email, phone)         |
| `TableCategory`    | Table groupings (e.g. Indoor, Outdoor, VIP)      |
| `Table`            | Individual tables with capacity and location   |
| `ReservationStatus`| Status labels for reservations                   |
| `Reservation`      | Booking linking customer, table, date, and time  |
| `Payment`          | Payment record for a reservation                 |
| `AuditLog`         | History of actions performed on reservations     |

## Prerequisites

- Python 3.10 or higher
- pip

## Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/Aleighx28/reservation_system.git
   cd reservation_system
   ```

2. **Create and activate a virtual environment**

   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS / Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**

   ```bash
   python manage.py migrate
   ```

5. **Create a superuser (optional, for admin access)**

   ```bash
   python manage.py createsuperuser
   ```

6. **Start the development server**

   ```bash
   python manage.py runserver
   ```

   The app will be available at `http://127.0.0.1:8000/`.

## API Endpoints

All endpoints return JSON responses.

### Customers

| Method | Endpoint                        | Description          |
|--------|---------------------------------|----------------------|
| GET    | `/customers/`                   | List all customers   |
| GET    | `/customers/<id>/`              | Customer detail      |
| GET/POST | `/customers/create/`          | Create customer      |
| GET/POST | `/customers/<id>/update/`     | Update customer      |
| GET/POST | `/customers/<id>/delete/`     | Delete customer      |

### Table Categories

| Method | Endpoint                              | Description            |
|--------|---------------------------------------|------------------------|
| GET    | `/table-categories/`                  | List categories        |
| GET    | `/table-categories/<id>/`             | Category detail        |
| GET/POST | `/table-categories/create/`         | Create category        |
| GET/POST | `/table-categories/<id>/update/`    | Update category        |
| GET/POST | `/table-categories/<id>/delete/`    | Delete category        |

### Tables

| Method | Endpoint                        | Description        |
|--------|---------------------------------|--------------------|
| GET    | `/tables/`                      | List all tables    |
| GET    | `/tables/<id>/`                 | Table detail       |
| GET/POST | `/tables/create/`             | Create table       |
| GET/POST | `/tables/<id>/update/`        | Update table       |
| GET/POST | `/tables/<id>/delete/`        | Delete table       |

### Reservation Statuses

| Method | Endpoint                                    | Description      |
|--------|---------------------------------------------|------------------|
| GET    | `/reservation-statuses/`                    | List statuses    |
| GET/POST | `/reservation-statuses/create/`           | Create status    |
| GET/POST | `/reservation-statuses/<id>/update/`      | Update status    |
| GET/POST | `/reservation-statuses/<id>/delete/`      | Delete status    |

### Reservations

| Method | Endpoint                          | Description                              |
|--------|-----------------------------------|------------------------------------------|
| GET    | `/reservations/`                  | List reservations (filter by `?customer=` or `?reservation_date=`) |
| GET    | `/reservations/<id>/`             | Reservation detail                       |
| GET/POST | `/reservations/create/`         | Create reservation                       |
| GET/POST | `/reservations/<id>/update/`    | Update reservation                       |
| GET/POST | `/reservations/<id>/cancel/`    | Cancel reservation                       |

### Payments

| Method | Endpoint                        | Description                              |
|--------|---------------------------------|------------------------------------------|
| GET    | `/payments/`                    | List payments (filter by `?reservation=`) |
| GET    | `/payments/<id>/`               | Payment detail                           |
| GET/POST | `/payments/create/`           | Create payment                           |
| GET/POST | `/payments/<id>/update/`      | Update payment                           |

### Audit Logs

| Method | Endpoint                        | Description                              |
|--------|---------------------------------|------------------------------------------|
| GET    | `/audit-logs/`                  | List audit logs (filter by `?reservation=`) |
| GET    | `/audit-logs/<id>/`             | Audit log detail                         |

### Admin Panel

| URL           | Description              |
|---------------|--------------------------|
| `/admin/`     | Django admin interface   |

## Validation Rules

- Guest count must be greater than 0
- End time must be later than start time
- Number of guests cannot exceed table capacity

## Example Usage

**List all customers:**

```bash
curl http://127.0.0.1:8000/customers/
```

**Create a reservation (POST):**

```bash
curl -X POST http://127.0.0.1:8000/reservations/create/ \
  -d "customer=1&table=1&status=1&reservation_date=2026-08-20&start_time=18:00&end_time=20:00&guests=4"
```

## Development Notes

- The default database is SQLite (`db.sqlite3`), created automatically after running migrations.
- Email is configured to use the console backend during development (emails print to the terminal).
- Change `SECRET_KEY` and set `DEBUG = False` before deploying to production.

## Author

[Aleighx28](https://github.com/Aleighx28)

## License

This project is open source and available for educational use.
