# SmartLogi Entity Relationship Diagram

This diagram represents the database structure of SmartLogi.

```mermaid
erDiagram
    SENDERS {
        int id PK
        string full_name
        string phone
        string email
        string address
    }

    RECIPIENTS {
        int id PK
        string full_name
        string phone
        string email
        string address
    }

    DRIVERS {
        int id PK
        string full_name
        string phone
        string email
        string vehicle_type
        int zone_id FK
        boolean is_available
    }

    ZONES {
        int id PK
        string name
        string city
        string description
    }

    PARCELS {
        int id PK
        int sender_id FK
        int recipient_id FK
        int zone_id FK
        int driver_id FK
        float weight
        string status
        text delivery_proof
    }

    DELIVERY_HISTORY {
        int id PK
        int parcel_id FK
        string status
        text note
        datetime created_at
    }

    USERS {
        int id PK
        string email
        string hashed_password
        string role
        int sender_id FK
        int driver_id FK
    }

    SENDERS ||--o{ PARCELS : sends
    RECIPIENTS ||--o{ PARCELS : receives
    ZONES ||--o{ DRIVERS : contains
    ZONES ||--o{ PARCELS : serves
    DRIVERS o|--o{ PARCELS : handles
    PARCELS ||--o{ DELIVERY_HISTORY : has
    SENDERS o|--o| USERS : account
    DRIVERS o|--o| USERS : account
