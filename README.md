# Inversor — Automated Crypto Trading Platform

Inversor is a full-stack automated cryptocurrency trading platform designed to manage algorithmic trading strategies, portfolio tracking, and subscription-based access in a secure and production-oriented environment.

The project was developed as a real-world system, with emphasis on backend reliability, automation, security, and operational workflows rather than experimental or retail-focused features.

---

## Repository Scope

This repository is shared for **portfolio and architectural demonstration purposes**.

Certain production credentials, datasets, and sensitive trading logic are intentionally omitted or simplified.  
The goal is to showcase **system design, backend engineering practices, automation workflows, and security architecture**.

---

## Core Capabilities

### Trading & Automation
- Automated trading bots:
  - DCA (Dollar Cost Averaging)
  - Signal-based bots
  - TradingView webhook bots
  - Grid strategies
- Spot and futures account support
- Event-driven and scheduled execution


## Application Screenshots

### Landing Page
![Landing Page](screenshots/landing.png)

### User Registration
![User Registration](screenshots/register.png)

### User Login
![User Login](screenshots/login.png)



### Portfolio & Account Management
- Real-time portfolio tracking
- Balance and transaction history
- Multi-account and exchange support

### Security & Credential Handling
- Encrypted API key storage using Fernet
- Environment-based configuration
- Secure authentication and session handling
- Role-based access control

### User & Subscription Management
- User registration and authentication
- Password and username recovery flows
- Subscription plans with CoinPayments (USDT)
- Admin controls for users, signals, and permissions

### Administrative & Operational Tools
- Signal and user group management
- Anti-leak and access control mechanisms
- Operational monitoring and logging utilities

---

## Technology Stack

### Backend
- Python / Django
- REST-based architecture
- Custom management commands for automation

### Frontend
- HTML, CSS, JavaScript
- Chart.js for data visualization

### Databases
- PostgreSQL (production)
- SQLite (development)

### External Integrations
- Binance API
- CoinPayments API

### Security
- Encrypted credential storage
- Environment-isolated secrets
- Secure API communication

### Deployment
- Railway (initial deployment)
- Heroku (production migration)
- Whitenoise for static asset handling

---

## Local Development Setup

### 1. Clone the repository
```bash
git clone https://github.com/your-username/inversor.git
cd inversor
```
---

### 2. Create and activate a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```
---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Configuration

### Environment Variables

Create a `.env` file in the project root and configure the following variables:

SECRET_KEY=your_secret_key  
DEBUG=True  
DATABASE_URL=your_postgresql_database_url  
EMAIL_HOST_USER=your_email  
EMAIL_HOST_PASSWORD=your_email_password  
COINPAYMENTS_API_KEY=your_coinpayments_public_key  
COINPAYMENTS_API_SECRET=your_coinpayments_private_key  
ENCRYPTION_KEY=your_fernet_encryption_key  

Sensitive credentials are intentionally not included in this repository.

---

## Database Migrations

Initialize the database schema by running:

```bash
python manage.py makemigrations  
python manage.py migrate  
```

---

## Running the Application

### Development Server

```bash
python manage.py runserver  
```

The application will be available at:  

```bash
http://127.0.0.1:8000/

```

---

## Management Commands

Run automated trading signal processors using:

```bash
python manage.py run_signals  
```

These commands are designed for background execution and scheduled operation.

---

## Testing

Execute the test suite with:

```bash
python manage.py test  
```

For best practices, use a separate testing database and environment.

---

## Project Structure Overview

inversor/  
- settings.py — global configuration and environment setup  
- urls.py — application routing  
- wsgi.py — deployment interface  

web/  
- models.py — database models  
- views.py — request handling and business logic  
- forms.py — user and API key forms  
- templates/ — frontend templates  
- static/ — CSS, JavaScript, and assets  

management/commands/  
- custom automation and trading commands  

---

## Deployment Notes

This project was deployed and operated in real environments.

Supported platforms:
- Railway (initial deployment)
- Heroku (production migration)

Key deployment considerations:
- Environment variables must be configured on the platform
- Database migrations must be executed after deployment
- Static files handled via Whitenoise

---

## License

This project is licensed under the MIT License.  
See the LICENSE file for full details.

---

## Final Notes

This repository represents a real-world automated trading system built with a strong emphasis on:

- Backend robustness and reliability
- Secure credential and secret management
- Automation and operational workflows
- Production readiness and maintainability

It is shared for architectural and engineering demonstration purposes, with sensitive production details intentionally omitted.

Inversor is not a toy project.  
It reflects production-minded system design, operational discipline, and security-first engineering.

---

## Why This Project Matters

Automated trading platforms operate as financial infrastructure, not simple applications.

This project demonstrates how such systems must be designed with institutional-level rigor, including:

- Deterministic and auditable behavior
- Strong security boundaries
- Observability and operational control
- Reliable automation under real-world constraints

Inversor illustrates how engineering discipline, not speculation, defines production-grade trading systems.