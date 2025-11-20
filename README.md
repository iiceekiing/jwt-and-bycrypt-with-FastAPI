```markdown
# FastAPI Auth Starter — bcrypt + JWT + Email OTP

> A minimal, production-minded FastAPI authentication starter demonstrating secure password hashing with **bcrypt**, token-based authentication with **JWT**, and optional email OTP verification.  
> Designed as a learning repository: complete explanations, examples, and ready-to-run code you can push to GitHub.

---

## Table of contents

- [Project Overview](#project-overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Repository Structure](#repository-structure)
- [Security Principles](#security-principles)
- [Getting Started (Local Development)](#getting-started-local-development)
  - [Prerequisites](#prerequisites)
  - [Environment variables](#environment-variables)
  - [Install & run](#install--run)
- [Usage & Example Requests](#usage--example-requests)
  - [Register](#register)
  - [Login (get access token)](#login-get-access-token)
  - [Protected endpoint example](#protected-endpoint-example)
  - [Email OTP Flow (example)](#email-otp-flow-example)
- [Code Overview (Important Files)](#code-overview-important-files)
  - [`app/core/hashing.py`](#appcorehashingpy)
  - [`app/core/jwt_handler.py`](#appcorejwthandlerpy)
  - [`app/email_utils.py`](#appemail_utilspy)
  - [`app/routes/auth.py`](#approutesauthpy)
- [Testing](#testing)
- [Deployment Tips](#deployment-tips)
- [TODO / Future Improvements](#todo--future-improvements)
- [Contributing](#contributing)
- [License](#license)

---

## Project Overview

This repository is a concise but thorough implementation of common authentication building blocks for web services:

- Secure password hashing using **bcrypt** (slow-by-design, salted hashes).
- JWT access tokens for stateless authentication (with expiration).
- Optional email-based OTP system for account verification / password reset.
- FastAPI endpoints for register, login, token refresh, and protected routes.
- Clean, easy-to-follow code so you can learn and extend.

The project favors **clarity and security best practices** over clever shortcuts.

---

## Features

- `POST /auth/register` — Create a new user (password hashed with bcrypt).
- `POST /auth/login` — Verify credentials and issue JWT.
- `GET /protected` — Example route requiring a valid JWT in `Authorization: Bearer <token>`.
- Email OTP utilities to send and verify one-time codes (can be backed by Redis or DB).
- Clear, commented utility modules for hashing and JWT handling.

---

## Tech Stack

- Python 3.11+ (recommended)
- FastAPI
- SQLAlchemy (ORM) — MySQL / PostgreSQL / SQLite
- bcrypt (for secure password hashing)
- PyJWT or `python-jose` (for JWT creation & verification)
- aiosmtplib (async SMTP client) or a managed provider SDK (SendGrid, Mailgun)
- Optional: Redis (for OTP storage and rate-limiting)

---

## Repository Structure

```

project/
├─ app/
│  ├─ core/
│  │  ├─ hashing.py         # bcrypt utilities (hash & verify)
│  │  ├─ jwt_handler.py     # create/verify JWT tokens
│  ├─ email_utils.py        # send email (async)
│  ├─ otp_utils.py          # generate + verify OTPs
│  ├─ models.py             # SQLAlchemy models (User)
│  ├─ crud.py               # DB CRUD functions
│  ├─ routes/
│  │  ├─ auth.py            # register, login, otp routes
│  ├─ main.py               # FastAPI app instance
├─ tests/
├─ Dockerfile
├─ docker-compose.yml
├─ README.md
├─ .env.example

```

---

## Security Principles

- **Passwords are never stored in plaintext.** Use bcrypt (salted).
- **Do not hardcode secrets.** Use environment variables or secret managers.
- **Set reasonable token expiry** (e.g., access token 15–60 minutes, refresh token longer).
- **Use HTTPS** for all production traffic.
- **Rate-limit authentication endpoints** and consider account lockouts or exponential backoff after repeated failures.
- **Use DKIM/SPF/DMARC** DNS records when sending from your domain to improve deliverability.

---

## Getting Started (Local Development)

### Prerequisites

- Python 3.11+
- pip (or poetry)
- (Optional) Docker & docker-compose
- A SMTP account for testing (Gmail with App Passwords, or SendGrid API key)

### Environment variables

Create a `.env` file (or use your environment manager) with the following variables:

```

# App & DB

APP_ENV=development
APP_SECRET_KEY=replace_with_a_long_random_secret
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60

# Database (example for SQLite)

DATABASE_URL=sqlite+aiosqlite:///./dev.db

# SMTP (for OTP / email)

SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_EMAIL=[you@example.com](mailto:you@example.com)
SMTP_PASSWORD=app-or-smtp-password

# Other (optional)

REDIS_URL=redis://localhost:6379/0

````

> **Important:** `APP_SECRET_KEY` must be long and random for production. Never commit `.env` to version control.

### Install & run

```bash
# create venv + activate
python -m venv .venv
source .venv/bin/activate

# install
pip install -r requirements.txt

# run migrations (if using alembic) or create DB
# example for SQLite: the project includes a sync/async DB init helper
python -m app.main
# or for development with auto-reload
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
````

---

## Usage & Example Requests

### Register

`POST /auth/register`

Payload:

```json
{
  "email": "alice@example.com",
  "password": "supersecure123",
  "name": "Alice"
}
```

Server will:

* Hash password with bcrypt and save the user.
* (Optional) send verification OTP.

### Login (get access token)

`POST /auth/login`

Payload:

```json
{
  "email": "alice@example.com",
  "password": "supersecure123"
}
```

Response:

```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "expires_in": 3600
}
```

### Protected endpoint example

Include header:

```
Authorization: Bearer <access_token>
```

Requests to routes marked as protected will decode the token, verify expiry and claims (e.g., `sub` user id).

### Email OTP Flow (example)

* `POST /auth/send-otp` — sends an OTP to email (stores OTP in redis/db with expiry).
* `POST /auth/verify-otp` — verifies OTP, marks email as verified.

---

## Code Overview (Important Files)

### `app/core/hashing.py`

* Encapsulates bcrypt password hashing and verification functions.
* Example functions: `hash_password(plain: str) -> str` and `verify_password(plain: str, hashed: str) -> bool`.

### `app/core/jwt_handler.py`

* Functions to create and verify JWT access tokens.
* Adds `exp` (expiry) claim, `sub` (subject) claim containing user id, and optionally `iat`.

### `app/email_utils.py`

* Async email sender (aiosmtplib) or wrappers for provider SDKs (SendGrid).
* Use this for OTP & transactional email.

### `app/routes/auth.py`

* Registration: hash password, create user, send verification OTP.
* Login: verify password and return JWT.

---

## Testing

* Add unit tests for:

  * `Hasher.hash_password` and `Hasher.verify_password`
  * JWT creation and verification
  * OTP generation, expiry and verification
* Use `pytest` and test DB fixtures (SQLite in-memory or test MySQL).
* For email logic, mock SMTP or provider SDK.

---

## Deployment Tips

* Use a proper DB (MySQL/Postgres) in production; avoid SQLite for concurrent workloads.
* Use a secret manager (Vault, AWS Secrets Manager) or environment variables for keys.
* Add monitoring: failed login attempts, email bounce rates, token reuse.
* Add logging and structured traces for security events.

---

## TODO / Future Improvements

* Refresh token implementation (rotate & revoke).
* Device/session tracking.
* OAuth2 social logins (Google, GitHub).
* Multi-factor authentication (TOTP).
* Audit logs & account activity endpoints.

---

## Contributing

1. Fork the repo
2. Create a feature branch (`git checkout -b feat/my-feature`)
3. Add tests and documentation
4. Open a PR with a clear description

---

## License

This project is provided for learning and demonstration. Choose a license for your repo (e.g. MIT) before publishing.

---

## Notes & References

* bcrypt recommended read: official bcrypt docs
* JWT recommended read: RFC 7519
* Use official SDKs for production sending (SendGrid, SES, Mailgun)

---
