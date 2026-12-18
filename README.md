# Unmatched-APP

A REST API backend for an informational and interactive web application dedicated to the tabletop game **Unmatched**.

The application is designed to help players explore the game's content, browse available sets and boxes, view heroes, cards, and abilities, and eventually train their knowledge of the game.

## Language & Audience

The primary language of the application will be **Ukrainian**. The project is primarily aimed at the Ukrainian Unmatched community, with a focus on providing accessible and structured game information for Ukrainian-speaking players.

## Features

- Browse available game sets and boxes.
- Retrieve detailed information about individual heroes.
- Explore hero cards and abilities.
- Search and filter game content.
- Structured access to game data through a REST API.

## Tech Stack

- **Python**
- **FastAPI** — REST API framework.
- **SQLAlchemy** — ORM and database interaction.
- **PostgreSQL** — relational database.
- **Alembic** — database migrations.
- **Pydantic** — data validation and response schemas.

## Architecture

The application follows a layered architecture, separating API endpoints, database models, repositories, and response schemas.

```text
app/
├── api/           # API endpoints and dependencies
├── core/          # Configuration, database and security
├── models/        # SQLAlchemy models
├── repositories/  # Database access layer
├── schemas/       # Pydantic schemas
└── main.py        # Application entry point

alembic/           # Database migrations
tests/             # Tests
```

## Development Status

The core business logic for the main game-related features is mostly implemented. Only a subset of the planned API endpoints is currently available.

User authentication, registration, and additional application features are planned for future development.

## Getting Started

### Prerequisites

- Python (version specified in `.python-version`)
- PostgreSQL
- [`uv`](https://docs.astral.sh/uv/)
- `git`

### 1. Clone the Repository

```bash
git clone https://github.com/volodymyr-tyrskyi/Unmatched-APP.git
cd Unmatched-APP
```

### 2. Install Dependencies

`uv` will automatically create `.venv` and install project dependencies from `pyproject.toml` and `uv.lock`:

```bash
uv sync
```

### 3. Configure Environment Variables

Copy the example environment file and fill in your local PostgreSQL credentials and secret key:

```bash
cp .env.example .env
```

Generate a `SECRET_KEY`:

```bash
uv run python -c "import secrets; print(secrets.token_hex(32))"
```

Update `.env` with your values:

```env
DEBUG=False
ENVIRONMENT=development

DB_HOST=127.0.0.1
DB_PORT=5432
DB_USER=your_db_user
DB_NAME=your_db_name
DB_PASSWORD=your_db_password

SECRET_KEY=your_generated_secret_key
```

### 4. Create the Database

Make sure PostgreSQL is running, then connect to PostgreSQL as an administrator:

```bash
sudo -u postgres psql
```

Create a database user and database:

```sql
CREATE USER your_db_user WITH PASSWORD 'your_db_password';
CREATE DATABASE your_db_name OWNER your_db_user;
```

Replace the credentials with the same values used in `.env`.

Exit PostgreSQL:

```sql
\q
```

### 5. Run Database Migrations

Apply Alembic migrations to create the database schema:

```bash
uv run alembic upgrade head
```

### 6. Seed Initial Data

Populate the database from the JSON files in `data/`:

```bash
uv run python -m scripts.seed_heroes
```

The script skips records that already exist in the database, so running it again will not create duplicates.

### 7. Start the Development Server

```bash
uv run uvicorn app.main:app --reload
```

Once running, the interactive API documentation is available at:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`
