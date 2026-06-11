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
   set JWT_SECRET_KEY=replace-this-secret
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

7. Seed at least one user record directly in MySQL so you can log in and obtain a JWT:

   ```sql
   INSERT INTO users (name, email, role)
   VALUES ('Admin User', 'admin@example.com', 'admin');
   ```

## API Endpoints

### Authentication

#### `POST /auth/login`

Returns a JWT for an existing user email.

Example request:

```json
{
  "email": "admin@example.com"
}
```

Example response:

```json
{
  "success": true,
  "data": {
    "access_token": "jwt-token-here",
    "user": {
      "id": 1,
      "name": "Admin User",
      "email": "admin@example.com",
      "role": "admin"
    }
  }
}
```

#### `curl`

```bash
curl -X POST http://127.0.0.1:5000/auth/login ^
  -H "Content-Type: application/json" ^
  -d "{\"email\":\"admin@example.com\"}"
```

### `GET /users`

Returns paginated users. Requires `Authorization: Bearer <token>`.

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

#### `curl`

```bash
curl "http://127.0.0.1:5000/users?page=1&limit=10" ^
  -H "Authorization: Bearer <jwt_token>"
```

### `GET /users?search=alice`

Searches by partial name or email. Requires JWT auth.

#### `curl`

```bash
curl "http://127.0.0.1:5000/users?search=alice" ^
  -H "Authorization: Bearer <jwt_token>"
```

### `GET /users/<id>`

Requires JWT auth.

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

#### `curl`

```bash
curl http://127.0.0.1:5000/users/1 ^
  -H "Authorization: Bearer <jwt_token>"
```

### `POST /users`

Requires JWT auth and an `admin` role.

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

Example forbidden response:

```json
{
  "success": false,
  "error": "Admin access required"
}
```

#### `curl`

```bash
curl -X POST http://127.0.0.1:5000/users ^
  -H "Authorization: Bearer <jwt_token>" ^
  -H "Content-Type: application/json" ^
  -d "{\"name\":\"Alice\",\"email\":\"alice@example.com\",\"role\":\"admin\"}"
```

## Postman Collection

Import [Software_Engineer_Assignment.postman_collection.json](d:/assignment/Software_Engineer_Assignment/postman/Software_Engineer_Assignment.postman_collection.json) from `postman/`.

- Set `base_url` to your local server, usually `http://127.0.0.1:5000`.
- Run `Login` first and copy the returned token into the `jwt_token` collection variable.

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
- JWT login is intentionally simplified to email-only lookup because the original assignment schema does not include a password column.
- The first login-capable user is seeded manually or already present in the database.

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
- Manual modifications: framework choice, validation rules, JWT flow design within the schema constraints, API response design, and assignment-specific documentation content
