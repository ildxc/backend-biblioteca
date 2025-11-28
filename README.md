# Library Management Backend

FastAPI backend for the library management system with PostgreSQL database, JWT authentication, and role-based access control.

## Features

- **Authentication**: JWT-based authentication with password hashing
- **Role Management**: Admin and Client roles with different permissions
- **User Management**: CRUD operations for users (Admin only)
- **Book Management**: CRUD operations for books (Admin only)
- **Loan Management**: Create and manage book loans
- **PostgreSQL Database**: Persistent data storage

## Setup

### Using Docker Compose (Recommended)

1. Make sure Docker and Docker Compose are installed
2. Run the following command from the `library-backend` directory:

```bash
docker-compose up --build
```

This will start:
- PostgreSQL database on port 5432
- FastAPI backend on port 8000

### Manual Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up PostgreSQL database and update the `DATABASE_URL` in `database.py` or set it as an environment variable:
```bash
export DATABASE_URL=postgresql://postgres:postgres@localhost:5432/library_db
```

3. Run the application:
```bash
python main.py
```

## Environment Variables

- `DATABASE_URL`: PostgreSQL connection string (default: `postgresql://postgres:postgres@localhost:5432/library_db`)
- `SECRET_KEY`: Secret key for JWT tokens (default: `your-secret-key-change-in-production`)

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register a new user
- `POST /api/auth/login` - Login and get access token
- `GET /api/auth/me` - Get current user information

### Users (Admin only)
- `GET /api/users` - List all users
- `GET /api/users/{id}` - Get user by ID
- `POST /api/users` - Create a new user
- `PUT /api/users/{id}` - Update user
- `DELETE /api/users/{id}` - Delete user

### Books (Admin only for create/update/delete)
- `GET /api/books` - List all books
- `GET /api/books/{id}` - Get book by ID
- `POST /api/books` - Create a new book
- `PUT /api/books/{id}` - Update book
- `DELETE /api/books/{id}` - Delete book

### Loans
- `GET /api/loans` - List loans (users see only their own, admins see all)
- `GET /api/loans/{id}` - Get loan by ID
- `POST /api/loans` - Create a new loan
- `PUT /api/loans/{id}` - Update loan (Admin only)
- `DELETE /api/loans/{id}` - Delete loan (Admin only)

## API Documentation

Once the server is running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Database Schema

- **Users**: id, email, hashed_password, full_name, role, is_active, created_at
- **Books**: id, title, author, isbn, category, status, created_at
- **Loans**: id, user_id, book_id, loan_date, due_date, return_date, status, created_at

## Security Notes

- Change the `SECRET_KEY` in production
- Use strong passwords
- Consider adding rate limiting for production
- Enable HTTPS in production

