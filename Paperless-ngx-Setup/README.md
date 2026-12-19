# Paperless-ngx Setup

A Docker-based document management system using Paperless-ngx, PostgreSQL and Valkey.

## Files
- docker-compose.example.yml: Docker services configuration.
- .env.example: PostgreSQL and Compose settings.
- docker-compose.env.example: Paperless application settings.

## Setup
1. Copy .env.example to .env.
2. Copy docker-compose.env.example to docker-compose.env.
3. Generate a strong unique PAPERLESS_SECRET_KEY and set a secure POSTGRES_PASSWORD.
4. Run: docker compose -f docker-compose.example.yml up -d
5. Open http://localhost:8000.

## Security
Never upload real environment files, passwords or secret keys to GitHub.
