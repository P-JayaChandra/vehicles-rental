# Velora — Vehicle Rental Management System (Major Project)

A Python/Flask vehicle-rental platform with customer booking, vehicle inventory, booking lifecycle, demo payments, administration, reporting and reusable domain services. It requires no third-party API keys.

## Main capabilities
- Customer registration, login, session management and booking history.
- Car and bike catalogue with search, category filters and vehicle details.
- Date-range validation and overlapping-booking protection.
- Transparent rental totals, refundable-deposit display and demo-only payment flow.
- Booking cancellation and administrator status management.
- Admin inventory management and dashboard.
- Reusable services for pricing, discounts, maintenance, reviews, notifications, audit events, analytics, CSV exports, backup helpers, pagination and security validation.
- Automated unit tests for the domain services.

## Technology
Python 3.10+, Flask, Flask-SQLAlchemy, MySQL, HTML, CSS, JavaScript and Bootstrap-style responsive custom UI. No API keys are used. Vehicle images in the demo catalogue use remote image URLs; replace with local assets for fully offline use.

## Windows setup
1. Install Python 3.10+ and MySQL Server. Create a database named `vehicle_rental`.
2. Open CMD in this folder and run:
   ```bat
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   copy .env.example .env
   ```
3. Edit `.env` with your MySQL username/password and a long random `SECRET_KEY`.
4. Initialize demo data and start the server:
   ```bat
   flask --app app init-db
   flask --app app run --debug
   ```
5. Open `http://127.0.0.1:5000`.

## Demo administrator
- Email: `admin@velora.com`
- Password: `Admin@123`
Change the password before any real deployment.

## Tests
```bat
python -m unittest discover -s tests -v
```

## Project structure
- `app.py` — Flask application, database models and web routes.
- `templates/` — customer and administrator pages.
- `static/` — styles and browser-side interactions.
- `core/` — domain services and reusable business rules.
- `tests/` — automated tests.

## Important project limitations
Payments are simulated for academic demonstration; no real money is collected and no card data is stored. The project is a substantial academic major-project foundation, not a production-certified rental/payment system. Production deployment should add CSRF protection, rate limiting, email verification, hardened secrets, database migrations, monitoring and a real payment provider after compliance review.

## Expanded major-project domain modules

The `core` package also contains independent business-rule services for insurance policies and claims, invoice generation and payment reconciliation, loyalty rewards, security deposits, fleet state transitions and odometer controls, incident workflows, branch geospatial calculations, driver eligibility, operating expenses, rental contracts, staff rosters, and compliance evidence tracking. These modules use Python's standard library and do not require external API keys.

They are domain-service foundations intended to be connected to persistent database tables and application routes as the project is extended. The modules compile and the included test suite passes.
