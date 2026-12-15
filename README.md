# FastAPI Social Media API

A backend REST API for a simple social-media application, built with **FastAPI** and **PostgreSQL**. It supports user registration and authentication, post management, and voting on posts.

## Features

- User registration with hashed passwords.
- JWT-based authentication using bearer tokens.
- Create, read, update, and delete posts.
- Post listing with pagination and title search.
- Post results include vote counts and are ordered by vote count.
- Add and remove votes, with a database constraint preventing duplicate votes by the same user on the same post.
- PostgreSQL persistence through SQLAlchemy.
- Database schema migrations with Alembic.
- Automated tests with pytest.
- Docker and Docker Compose configuration.
- GitHub Actions workflow for testing, building and publishing a Docker image, and triggering deployment to Render.

## Tech stack

| Area | Technologies |
|---|---|
| API | Python 3.12, FastAPI, Uvicorn |
| Database | PostgreSQL, SQLAlchemy |
| Validation and settings | Pydantic, pydantic-settings |
| Authentication | JWT (python-jose), OAuth2 password flow |
| Password hashing | Passlib, bcrypt |
| Migrations | Alembic |
| Testing | pytest, FastAPI TestClient |
| Containers | Docker, Docker Compose |
| CI/CD | GitHub Actions, Docker Hub, Render |

## Project structure

```text
.
├── .github/
│   └── workflows/
│       └── build-deploy.yml
├── alembic/
│   └── versions/
├── app/
│   ├── routers/
│   │   ├── auth.py
│   │   ├── post.py
│   │   ├── user.py
│   │   └── votes.py
│   ├── config.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   ├── oauth2.py
│   ├── schemas.py
│   └── utils.py
├── tests/
├── Dockerfile
├── docker-compose-dev.yml
├── docker-compose-prod.yml
├── requirements.txt
└── requirements_dev.txt
```

## Getting started

### Prerequisites

- Python 3.12
- PostgreSQL
- Git

For the containerized setup, install Docker Desktop or Docker Engine with the Docker Compose plugin.

### 1. Clone the repository

```bash
git clone https://github.com/elsewedy-mo/Fast_API.git
cd Fast_API
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

For running the API:

```bash
python -m pip install -r requirements.txt
```

For development and tests:

```bash
python -m pip install -r requirements_dev.txt
```

### 4. Configure environment variables

Copy the example file:

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

macOS / Linux:

```bash
cp .env.example .env
```

Set the values in `.env` for your PostgreSQL database and application. The application requires:

| Variable | Description |
|---|---|
| `DATABASE_HOSTNAME` | PostgreSQL host |
| `DATABASE_PORT` | PostgreSQL port, usually `5432` |
| `DATABASE_USERNAME` | PostgreSQL username |
| `DATABASE_PASSWORD` | PostgreSQL password |
| `DATABASE_NAME` | Application database name |
| `SECRET_KEY` | A strong, randomly generated key used to sign JWTs |
| `ALGORITHM` | JWT signing algorithm (the project uses `HS256` in its examples) |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Access-token lifetime in minutes |

Keep `.env` private. It is ignored by Git; never commit real credentials or signing keys.

### 5. Apply database migrations

After configuring the database and environment variables, run:

```bash
alembic upgrade head
```

### 6. Start the API

```bash
uvicorn app.main:app --reload
```

The API will be available at:

- Base URL: http://127.0.0.1:8000
- Interactive Swagger documentation: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Run with Docker Compose

The development Compose file starts the API and a PostgreSQL container.

1. Create a local `.env` file as described above.
2. Add the following Compose-specific variables to `.env`:

```dotenv
POSTGRES_PASSWORD=choose_a_local_database_password
POSTGRES_DB=fastapi
```

3. Configure the application to connect to the Compose database:
   - Set `DATABASE_HOSTNAME=postgres`.
   - Set `DATABASE_NAME` to the same value as `POSTGRES_DB`.
   - Set `DATABASE_PASSWORD` to the same value as `POSTGRES_PASSWORD`.
   - Keep `DATABASE_PORT=5432`.

4. Start the services:

```bash
docker compose -f docker-compose-dev.yml up --build
```

To stop the services:

```bash
docker compose -f docker-compose-dev.yml down
```

The Compose file uses a named volume for PostgreSQL data. Do not use `docker compose down -v` unless you intentionally want to remove that volume and its database data.

## API overview

All routes are available in the interactive API documentation at `/docs`.

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/users/` | Register a user |
| `GET` | `/users/` | List users |
| `GET` | `/users/{id}` | Get a user |
| `POST` | `/login/` | Authenticate and receive a JWT |
| `GET` | `/posts/` | List posts, with pagination and title search |
| `POST` | `/posts/` | Create a post |
| `GET` | `/posts/{id}` | Get a post |
| `PUT` | `/posts/{id}` | Update a post |
| `DELETE` | `/posts/{id}` | Delete a post |
| `POST` | `/votes/` | Add or remove a vote |

Protected endpoints require an access token in the HTTP `Authorization` header:

```text
Authorization: Bearer <access_token>
```

The login endpoint uses the OAuth2 password form and returns an access token with the `bearer` token type.

## Running tests

Configure environment variables for a PostgreSQL database that the test suite can use. The test configuration connects to a database whose name is the configured `DATABASE_NAME` with `_test` appended.

Then run:

```bash
pytest -v
```

The tests use a separate test database. Do not point the test configuration at a database containing data you need to keep: the test fixtures recreate the test tables.

## CI/CD

The GitHub Actions workflow in `.github/workflows/build-deploy.yml`:

1. Runs on pushes and pull requests.
2. Sets up Python 3.12 and installs development dependencies.
3. Runs the pytest suite against a PostgreSQL service.
4. Builds the Docker image.
5. On pushes to `main`, publishes `elsewedy1/fastapi` to Docker Hub with `latest` and commit-SHA tags.
6. After the build job succeeds on a push to `main`, triggers the configured Render deploy hook.

The workflow uses GitHub Actions secrets for the Docker Hub credentials and Render deploy hook. Configure those secrets in the repository settings; do not put their values in workflow files.

## Configuration and security notes

- Supply credentials through environment variables; do not commit `.env`.
- Use a unique, strong `SECRET_KEY` outside local development.
- Restrict CORS origins to the frontend domains that should access the API before deploying for a real production workload.
- Keep production database credentials and deployment secrets in the hosting provider's environment settings or GitHub Actions secrets.

## License

No license is currently specified. If you intend others to reuse, modify, or distribute this project, consider adding an appropriate license.
