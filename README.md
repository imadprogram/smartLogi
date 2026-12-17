# SmartLogi

SmartLogi is a Smart Delivery Management System (SDMS) built with FastAPI and PostgreSQL. It manages parcel deliveries, senders, recipients, drivers, delivery zones, tracking history, and AI-powered customer support.

## Features

- JWT authentication and role-based access control.
- Admin, sender, and driver roles.
- CRUD operations for parcels, senders, recipients, drivers, and zones.
- Parcel assignment and driver-zone validation.
- Parcel lifecycle and delivery history tracking.
- Delivery proof requirement.
- Parcel filtering, sorting, and pagination.
- AI customer support chatbot powered by Google Gemini.
- Interactive API documentation with Swagger UI.

## Tech Stack

- Python 3.14+
- FastAPI
- PostgreSQL
- SQLAlchemy 2
- Alembic
- Pydantic
- JWT authentication
- Google Gemini API
- HTTPX
- uv

## Architecture

The application follows a modular monolith architecture.

Each feature is separated into its own module and follows:

Router → Service → Repository → Database

## Project Structure

```text
src/smartlogi/
├── auth/
├── chatbot/
├── database/
├── delivery_history/
├── drivers/
├── parcels/
├── recipients/
├── senders/
├── zones/
└── main.py


### 1. Clone the repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd SmartLogi
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql+psycopg://USERNAME:PASSWORD@localhost:5432/smartlogi
JWT_SECRET_KEY=your_secret_key
GEMINI_API_KEY=your_gemini_api_key
```

### 4. Create the PostgreSQL database

Create a PostgreSQL database named `smartlogi` and configure the credentials in `.env`.

### 5. Apply database migrations

```bash
uv run alembic upgrade head
```

### 6. Create an administrator account

```bash
uv run python -m smartlogi.auth.create_admin
```

### 7. Start the development server

```bash
uv run fastapi dev src/smartlogi/main.py
```

## API Documentation

Once the server is running:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Main API Routes

| Module | Endpoint |
|---|---|
| Authentication | `/auth/register` |
| Authentication | `/auth/login` |
| Authentication | `/auth/me` |
| Senders | `/senders/` |
| Sender Profile | `/senders/me` |
| Recipients | `/recipients/` |
| Drivers | `/drivers/` |
| Driver Profile | `/drivers/me` |
| Zones | `/zones/` |
| Parcels | `/parcels/` |
| Parcel History | `/parcels/{parcel_id}/history` |
| Customer Support | `/chatbot/` |

Most protected endpoints require a JWT Bearer token.

## Environment Security

Never commit `.env` or expose API keys, database passwords, or JWT secrets.

## Documentation

- [Entity Relationship Diagram (ERD)](docs/ER_DIAGRAM.md)
- [System Architecture Diagram](docs/ARCHITECTURE.md)
