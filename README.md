# Task Manager API

A RESTful API for a simple task manager application built with Django and Django REST Framework. The API provides user authentication using JWT tokens and allows users to perform CRUD operations on tasks.

## Features

- 🔐 **User Authentication**: JWT-based authentication with registration and login
- 📝 **Task Management**: Full CRUD operations for tasks
- 🔍 **Filtering & Search**: Filter tasks by completion status and search by title/description
- 📑 **Pagination**: Built-in pagination for task lists
- 📚 **API Documentation**: Interactive Swagger/OpenAPI documentation
- ✅ **Comprehensive Testing**: Unit tests with excellent coverage
- 🛡️ **Security**: CORS support and secure JWT implementation

## Tech Stack

- **Backend**: Django 5.2, Django REST Framework
- **Database**: SQLite (easily configurable for PostgreSQL/MySQL)
- **Authentication**: JWT (using djangorestframework-simplejwt)
- **Documentation**: drf-yasg (Swagger/OpenAPI)
- **Testing**: Django Test Framework

## API Endpoints

### Authentication

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST   | `/api/auth/register/` | User registration | No |
| POST   | `/api/auth/login/` | User login | No |
| GET    | `/api/auth/profile/` | Get user profile | Yes |

### Tasks

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET    | `/api/tasks/` | List all user tasks | Yes |
| POST   | `/api/tasks/` | Create new task | Yes |
| GET    | `/api/tasks/{id}/` | Get task details | Yes |
| PUT    | `/api/tasks/{id}/` | Update task | Yes |
| PATCH  | `/api/tasks/{id}/` | Partially update task | Yes |
| DELETE | `/api/tasks/{id}/` | Delete task | Yes |
| PATCH  | `/api/tasks/{id}/toggle/` | Toggle task completion | Yes |

### Query Parameters

- `completed` - Filter by completion status (true/false)
- `search` - Search in title and description
- `ordering` - Order by: created_at, updated_at, title (use - for descending)
- `page` - Page number for pagination

## Installation & Setup

### Prerequisites

- Python 3.8+
- pip
- Git

### 1. Clone the Repository

```bash
git clone <repository-url>
cd zippee_backend_dev_assignment
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\\Scripts\\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser (Optional)

```bash
python manage.py createsuperuser
```

### 6. Run Development Server

```bash
python manage.py runserver
```

The API will be available at `http://127.0.0.1:8000/`

## API Documentation

Once the server is running, you can access the interactive API documentation:

- **Swagger UI**: `http://127.0.0.1:8000/swagger/`
- **ReDoc**: `http://127.0.0.1:8000/redoc/`
- **JSON Schema**: `http://127.0.0.1:8000/swagger.json`

## Usage Examples

### 1. User Registration

```bash
curl -X POST http://127.0.0.1:8000/api/auth/register/ \\
  -H "Content-Type: application/json" \\
  -d '{
    "username": "john_doe",
    "email": "john@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "password": "secure_password123",
    "password_confirm": "secure_password123"
  }'
```

### 2. User Login

```bash
curl -X POST http://127.0.0.1:8000/api/auth/login/ \\
  -H "Content-Type: application/json" \\
  -d '{
    "username": "john_doe",
    "password": "secure_password123"
  }'
```

### 3. Create Task

```bash
curl -X POST http://127.0.0.1:8000/api/tasks/ \\
  -H "Content-Type: application/json" \\
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \\
  -d '{
    "title": "Complete project",
    "description": "Finish the task manager API",
    "completed": false
  }'
```

### 4. List Tasks with Filters

```bash
# Get all tasks
curl -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \\
  http://127.0.0.1:8000/api/tasks/

# Get only completed tasks
curl -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \\
  "http://127.0.0.1:8000/api/tasks/?completed=true"

# Search tasks
curl -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \\
  "http://127.0.0.1:8000/api/tasks/?search=project"
```

## Testing

### Run All Tests

```bash
python manage.py test
```

### Run Tests with Coverage

```bash
pip install coverage
coverage run --source='.' manage.py test
coverage report
coverage html  # Generates HTML report
```

### Test Coverage

The test suite includes:

- **Model Tests**: Task model functionality
- **Authentication Tests**: Registration, login, profile endpoints
- **API Tests**: All CRUD operations for tasks
- **Authorization Tests**: Proper user isolation
- **Validation Tests**: Input validation and error handling
- **Filtering Tests**: Search and filter functionality

## Project Structure

```
task_manager/
├── authentication/          # User authentication app
│   ├── serializers.py      # User serializers
│   ├── views.py            # Auth views
│   ├── urls.py             # Auth URLs
│   └── tests.py            # Auth tests
├── tasks/                  # Task management app
│   ├── models.py           # Task model
│   ├── serializers.py      # Task serializers
│   ├── views.py            # Task views
│   ├── urls.py             # Task URLs
│   ├── admin.py            # Django admin config
│   └── tests.py            # Task tests
├── task_manager/           # Main project settings
│   ├── settings.py         # Django settings
│   ├── urls.py             # Main URL config
│   └── wsgi.py             # WSGI config
├── manage.py               # Django management script
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Configuration

### Environment Variables (Optional)

You can create a `.env` file for environment-specific settings:

```env
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=sqlite:///db.sqlite3
```

### Settings Customization

Key settings in `task_manager/settings.py`:

- **JWT Settings**: Token lifetime, rotation, blacklisting
- **CORS Settings**: Allowed origins for cross-origin requests
- **Pagination**: Default page size (currently 10)
- **Database**: Easily switch from SQLite to PostgreSQL/MySQL

## Security Features

- JWT-based authentication with token rotation
- Password validation
- CORS protection
- User isolation (users can only access their own tasks)
- Input validation and sanitization

## Deployment Notes

For production deployment:

1. Set `DEBUG = False`
2. Configure proper `ALLOWED_HOSTS`
3. Use environment variables for sensitive data
4. Setup PostgreSQL/MySQL instead of SQLite
5. Configure proper CORS settings
6. Use a production WSGI server (gunicorn)
7. Setup static file serving

## API Response Format

### Success Response
```json
{
  "id": 1,
  "title": "Complete project",
  "description": "Finish the task manager API",
  "completed": false,
  "created_at": "2024-03-08T10:30:00Z",
  "updated_at": "2024-03-08T10:30:00Z"
}
```

### Error Response
```json
{
  "detail": "Error message",
  "errors": {
    "field_name": ["Error description"]
  }
}
```

### Paginated Response
```json
{
  "count": 25,
  "next": "http://127.0.0.1:8000/api/tasks/?page=2",
  "previous": null,
  "results": [...]
}
```
