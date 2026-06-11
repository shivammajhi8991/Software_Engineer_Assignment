# Software Engineer Assignment

This repository contains a Flask-based, API-first user service backed by MySQL. The implementation keeps the assignment structure modular with `routes`, `models`, and `services`.

## Tech Choice

I chose Flask because this assignment is API-centric and relatively small in scope. Flask keeps the request lifecycle, routing, and dependency surface straightforward while still supporting clean layering through blueprints and service modules.

## Project Structure

```text
app/
  models/
  routes/
  services/
config.py
run.py
requirements.txt
```

## Setup Instructions

1. Create and activate a virtual environment.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Create the MySQL database:

   ```sql
   CREATE DATABASE users;
   ```

4. Set the database connection string:

   ```bash
   set DATABASE_URL=mysql+pymysql://root:password@localhost/users
   ```

5. Create the table:

   ```sql
   CREATE TABLE users (
     id INT PRIMARY KEY AUTO_INCREMENT,
     name VARCHAR(255) NOT NULL,
     email VARCHAR(255) NOT NULL UNIQUE,
     role VARCHAR(100) NOT NULL
   );
   ```

6. Start the API:

   ```bash
   python run.py
   ```

## API Endpoints

### `GET /users`

Returns paginated users.

Example request:

```http
GET /users?page=1&limit=10
```

Example response:

```json
{
  "success": true,
  "items": [
    {
      "id": 1,
      "name": "Alice",
      "email": "alice@example.com",
      "role": "admin"
    }
  ],
  "page": 1,
  "limit": 10,
  "total": 1
}
```

### `GET /users?search=alice`

Searches by partial name or email.

### `GET /users/<id>`

Example success response:

```json
{
  "success": true,
  "data": {
    "id": 1,
    "name": "Alice",
    "email": "alice@example.com",
    "role": "admin"
  }
}
```

Example error response:

```json
{
  "success": false,
  "error": "User not found"
}
```

### `POST /users`

Example request:

```json
{
  "name": "Alice",
  "email": "alice@example.com",
  "role": "admin"
}
```

Example success response:

```json
{
  "success": true,
  "data": {
    "id": 1,
    "name": "Alice",
    "email": "alice@example.com",
    "role": "admin"
  }
}
```

Example duplicate email response:

```json
{
  "success": false,
  "error": "Email already exists"
}
```

Example validation response:

```json
{
  "success": false,
  "error": "Invalid email format"
}
```

## Database Schema

- Database: `users`
- Table: `users`
- Columns:
  - `id` `INT` primary key auto-increment
  - `name` `VARCHAR(255)` not null
  - `email` `VARCHAR(255)` not null unique
  - `role` `VARCHAR(100)` not null

## Assumptions

- The MySQL server is available locally or through a reachable connection string in `DATABASE_URL`.
- The `users` table is created manually as requested by the assignment.
- Pagination defaults to `page=1` and `limit=10` when not provided.

## Short Answers

### 1. Why did you choose Flask?

Flask matches the assignment well because the API surface is small, and the framework makes it easy to separate routing, domain logic, and persistence without introducing extra project complexity.

### 2. How would you scale this system?

- Add indexes for frequently queried fields such as `email` and searchable fields used in filtering.
- Deploy behind a load balancer with multiple stateless API instances.
- Introduce caching for repeated list queries and user lookups.
- Move long-running work to background jobs if the system grows beyond CRUD.
- Add observability with structured logs, metrics, and tracing.

### 3. What changes would you make for production?

- Move configuration to environment variables and secrets management.
- Add migrations with Alembic or Flask-Migrate instead of manual schema setup.
- Add authentication and authorization, such as JWT plus role checks.
- Add automated tests, CI, request logging, and stricter input validation.
- Run with a production WSGI server such as Gunicorn behind Nginx.

## AI Usage Declaration

- AI tools used: Codex / GPT-5
- AI-generated parts: initial project scaffolding, endpoint implementation, and README draft
- Manual modifications: framework choice, validation rules, API response design, and assignment-specific documentation content
