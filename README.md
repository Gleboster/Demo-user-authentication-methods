# User Authentication Methods Demo

**Educational project** showcasing three common authentication strategies used in modern web applications. The code is intentionally minimal and focused on clarity rather than production‑ready security or features.

---

## 📚 What You Will Learn

This repository is based on the tutorial series
[FastAPI Authentication – Part 4: Session, JWT, & Basic Auth](https://www.youtube.com/watch?v=J6NLw0N25UM&list=PLJRZ-VRQVwjcFJP1CGhvIsJliRDuMI5Ot&index=4).
It demonstrates how to implement:

1. **Basic Authentication** – credentials are sent on each request via the `Authorization: Basic …` header.
2. **Session‑Based Authentication** – a server‑side session record stored in the database, referenced by a token (usually a cookie).
3. **JWT Access/Refresh Tokens** – stateless access tokens with short lifetimes and refresh tokens for obtaining new access tokens.

The goal is to help you understand the *behaviour* and *trade‑offs* of each approach, not to provide a ready‑to‑deploy product.

---

## 📂 Repository Layout

```
user_auth_methods/
├─ basic_auth/                # Simple Basic‑Auth example
│   ├─ src/                  # Application code (FastAPI routers, services, DB layer)
│   ├─ alembic/              # DB migration scripts
│   └─ bootstrap/main.py     # ``uvicorn`` entry point
│
├─ session_based_auth/       # Session (DB‑backed) authentication
│   ├─ src/                  # Mirrors the structure of ``basic_auth``
│   ├─ alembic/              # Separate migration history
│   └─ bootstrap/main.py
│
├─ jwt_access_refresh_auth/  # JWT with access + refresh tokens
│   ├─ src/                  # Core, mappers, services, security utils
│   ├─ alembic/              # Migration scripts for users & refresh tokens
│   └─ bootstrap/main.py
│
├─ docs/                     # Design notes, testing guidelines, ideas
├─ .env                      # Environment file (DB connection, secret keys)
├─ requirements.txt          # Python dependencies
└─ README.md                 # **You are reading it!**
```

Each sub‑project contains its own FastAPI application, database models, services and Alembic migration history. They are deliberately isolated so you can run them independently and compare the code patterns.

---

## 🛠️ Prerequisites

- **Python 3.12** (the code uses type‑hints from `typing` and `|` union syntax).
- **PostgreSQL** (any recent version). The project expects a database URL in the `.env` file, e.g.:
  ```
  DB_HOST=localhost
  DB_PORT=5432
  DB_USER=postgres
  DB_PASSWORD=yourpassword
  DB_NAME=user_auth_demo
  ```
- **Poetry / pip** – to install the dependencies listed in `requirements.txt`.

---

## 🚀 Getting Started

```bash
# 1️⃣ Clone the repository
git clone https://github.com/yourname/user_auth_methods.git
cd user_auth_methods

# 2️⃣ Create a virtual environment and install deps
python -m venv .venv
source .venv/Scripts/activate   # Windows
# or: source .venv/bin/activate   # Unix/macOS
pip install -r requirements.txt

# 3️⃣ Create a .env file (copy the example values above) and create the DB
createdb user_auth_demo
```

### Apply database migrations for each sub‑project

```bash
# Basic Auth migrations
cd basic_auth/alembic
alembic upgrade head
cd ../..

# Session‑based auth migrations
cd session_based_auth/alembic
alembic upgrade head
cd ../..

# JWT migrations
cd jwt_access_refresh_auth/alembic
alembic upgrade head
cd ../..
```

### Run an example API

```bash
# Basic Auth (available at http://127.0.0.1:8000)
uvicorn basic_auth.bootstrap.main:app --reload

# Session‑based Auth (different port)
uvicorn session_based_auth.bootstrap.main:app --port 8001 --reload

# JWT (different port)
uvicorn jwt_access_refresh_auth.bootstrap.main:app --port 8002 --reload
```

---

## 📡 How to Use the Endpoints

### 1️⃣ Basic Auth

```bash
# Register a user (no auth required)
curl -X POST http://127.0.0.1:8000/basic_auth/users \
  -H "Content-Type: application/json" \
  -d '{"username":"alice","bio":"Alice in wonderland","password":"secret"}'

# Login – send credentials via HTTP Basic header
TOKEN=$(echo -n "alice:secret" | base64)
curl http://127.0.0.1:8000/basic_auth/protected \
  -H "Authorization: Basic $TOKEN"
```

### 2️⃣ Session‑Based Auth

```bash
# Register (same endpoint shape as Basic Auth)
curl -X POST http://127.0.0.1:8001/session_based_auth/users \
  -H "Content-Type: application/json" \
  -d '{"username":"bob","bio":"Bob the builder","password":"builder"}'

# Login – obtain a session token (UUID)
SESSION=$(curl -s -X POST http://127.0.0.1:8001/session_based_auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"bob","password":"builder"}' | jq -r .session_token)

# Access protected resource – token passed as a header (for demo purposes)
curl http://127.0.0.1:8001/session_based_auth/protected \
  -H "Authorization: Bearer $SESSION"
```
> **Note**: The tutorial later shows cookie handling; the current code only checks the token header.

### 3️⃣ JWT Access/Refresh Tokens

```bash
# Register
curl -X POST http://127.0.0.1:8002/jwt_access_refresh_auth/users \
  -H "Content-Type: application/json" \
  -d '{"username":"carol","bio":"Carol the analyst","password":"analysis"}'

# Login – receive {access_token, refresh_token}
TOKENS=$(curl -s -X POST http://127.0.0.1:8002/jwt_access_refresh_auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"carol","password":"analysis"}')
ACCESS=$(echo $TOKENS | jq -r .access_token)
REFRESH=$(echo $TOKENS | jq -r .refresh_token)

# Use access token
curl http://127.0.0.1:8002/jwt_access_refresh_auth/protected \
  -H "Authorization: Bearer $ACCESS"

# When the access token expires, obtain a new one with the refresh token
NEW=$(curl -s -X POST http://127.0.0.1:8002/jwt_access_refresh_auth/refresh \
  -H "Content-Type: application/json" \
  -d "{\"refresh_token\": \"$REFRESH\"}")
NEW_ACCESS=$(echo $NEW | jq -r .access_token)
```

---

## 🗂️ Inside the Code

- **`src/core`** – DTOs, mappers, security helpers (e.g., password hasher, JWT encoder).
- **`src/services`** – Business logic (auth, user management).
- **`src/api/vX/handlers`** – FastAPI route definitions.
- **`src/api/vX/dependencies`** – Dependency‑injection utilities for DB sessions and auth services.
- **`src/infrastructure/db`** – SQLAlchemy models, async engine, Data‑Access‑Layer (DAL) classes.
- **`alembic`** – Migration scripts; each sub‑project keeps its own history to stay independent.

---

## 📜 License & Disclaimer

This code is provided **as‑is** for educational purposes. It is not intended for production use. No warranty is expressed or implied.

Feel free to fork, experiment, and adapt the patterns to your own projects.

