# First API with PostgreSQL & Docker

## Description

This project is a Flask REST API connected to a PostgreSQL database running inside Docker.

## Technologies Used

- Python
- Flask
- PostgreSQL
- Docker
- Docker Compose

## Setup

1. Clone the repository

```bash
git clone <your-github-repo>
```

2. Create .env

```
DATABASE_URL=postgresql://postgres:password@localhost:5432/firstapi
```

3. Start Docker

```bash
docker compose up --build
```

## API Endpoints

### Home

GET /

### About

GET /about

### Get Users

GET /users

### Add User

POST /users

Example JSON

```json
{
    "name":"Sreeja",
    "email":"sreeja@gmail.com"
}
```

## Persistence

Data remains available after restarting the PostgreSQL container because Docker Volume is used.
