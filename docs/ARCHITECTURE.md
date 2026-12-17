# SmartLogi System Architecture

SmartLogi follows a modular monolith architecture with separated business and data access layers.

## Architecture Diagram

```mermaid
flowchart TD
    Client["Client / Swagger UI"]

    subgraph API["FastAPI Application"]
        Main["main.py"]
        Routers["Feature Routers"]
        Schemas["Pydantic Schemas"]
        Auth["Authentication & Authorization<br/>JWT / Role Checks"]
    end

    subgraph Business["Business Logic Layer"]
        Services["Feature Services"]
    end

    subgraph Data["Data Access Layer"]
        Repositories["Repositories"]
        Models["SQLAlchemy Models"]
        DB[("PostgreSQL Database")]
    end

    subgraph AI["AI Integration"]
        ChatService["Chatbot Service"]
        LLM["Gemini LLM Client"]
        Gemini["Google Gemini API"]
    end

    Migrations["Alembic Migrations"]

    Client --> Main
    Main --> Routers
    Routers --> Schemas
    Routers --> Auth
    Routers --> Services
    Services --> Repositories
    Repositories --> Models
    Models --> DB

    Routers --> ChatService
    ChatService --> LLM
    LLM --> Gemini
    ChatService --> Services

    Migrations --> DB
```

## Main Components

### 1. Presentation Layer
- FastAPI application.
- Feature routers expose REST API endpoints.
- Pydantic schemas validate requests and responses.

### 2. Authentication and Authorization
- JWT-based authentication.
- Role-based access control for administrators, senders, and drivers.
- Parcel ownership and assignment checks.

### 3. Business Logic Layer
- Services implement application rules.
- Handles parcel creation, assignment, status updates, and delivery history.

### 4. Data Access Layer
- Repositories handle database queries.
- SQLAlchemy models represent database entities.
- PostgreSQL stores application data.

### 5. AI Integration
- Chatbot service prepares verified parcel information.
- Gemini LLM client sends requests to Google Gemini.
- The chatbot uses delivery history to answer tracking questions.

### 6. Database Migrations
- Alembic manages database schema changes and versioning.

## Request Flow

The standard application flow is:

Client → Router → Service → Repository → Database

Authentication and authorization dependencies protect the relevant endpoints.

The chatbot also communicates with the external Gemini API.
