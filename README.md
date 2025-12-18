# Little Lemon Restaurant - Django REST API

A full-featured restaurant management system built with Django and Django REST Framework for the Little Lemon restaurant capstone project.

## 📋 Project Overview

This project provides REST APIs for:
- **Menu Management**: CRUD operations for menu items
- **Table Booking**: Reserve tables with authentication
- **User Authentication**: Registration, login/logout with token-based auth

## 🏗️ Project Structure

```
littlelemon/
├── manage.py                   # Django management script
├── db.sqlite3                  # SQLite database
├── littlelemon/               # Project configuration
│   ├── settings.py            # Project settings
│   ├── urls.py                # Main URL routing
│   └── wsgi.py                # WSGI configuration
├── restaurant/                # Restaurant app
│   ├── models.py              # Menu and Booking models
│   ├── views.py               # API views
│   ├── serializers.py         # DRF serializers
│   ├── urls.py                # App URL routing
│   ├── admin.py               # Admin configuration
│   └── static/                # Static files (images, CSS)
├── templates/                 # HTML templates
│   └── index.html             # Homepage
└── tests/                     # Unit tests
    ├── test_models.py         # Model tests
    └── test_views.py          # View tests
```

## 🚀 Features

### 1. Static Routes
- Homepage with Little Lemon branding
- Static file serving (logo, images)

### 2. Database Models
- **Menu Model**: Title, Price, Inventory
- **Booking Model**: Name, Number of Guests, Booking Date

### 3. REST APIs

#### Menu API
- `GET /restaurant/menu/` - List all menu items
- `POST /restaurant/menu/` - Create new menu item
- `GET /restaurant/menu/<id>` - Retrieve specific menu item
- `PUT /restaurant/menu/<id>` - Update menu item
- `DELETE /restaurant/menu/<id>` - Delete menu item

#### Table Booking API (Secured with Token Authentication)
- `GET /restaurant/booking/tables/` - List all bookings
- `POST /restaurant/booking/tables/` - Create new booking
- `GET /restaurant/booking/tables/<id>` - Retrieve specific booking
- `PUT /restaurant/booking/tables/<id>` - Update booking
- `DELETE /restaurant/booking/tables/<id>` - Delete booking

#### Authentication Endpoints
- `POST /auth/users/` - Register new user
- `GET /auth/users/` - List users
- `POST /auth/token/login/` - Login and get token
- `POST /auth/token/logout/` - Logout
- `POST /restaurant/api-token-auth/` - Get auth token

### 4. Security
- Token-based authentication using Django REST Framework
- Djoser for user management
- Booking API requires authentication

### 5. Testing
- Unit tests for models
- Unit tests for API views
- Full test coverage for Menu operations

## 🛠️ Technologies Used

- **Django 6.0** - Web framework
- **Django REST Framework 3.16.1** - REST API toolkit
- **Djoser 2.3.3** - Authentication endpoints
- **SQLite** - Database
- **Python 3.12** - Programming language

## 📦 Installation & Setup

### Prerequisites
- Python 3.12 or higher
- pip (Python package manager)

### Step 1: Set up Virtual Environment
```bash
# Create virtual environment
python3 -m venv workspace

# Activate virtual environment
source workspace/bin/activate  # On macOS/Linux
# OR
workspace\Scripts\activate     # On Windows
```

### Step 2: Install Dependencies
```bash
pip install django djangorestframework djoser
```

### Step 3: Apply Migrations
```bash
cd littlelemon
python manage.py migrate
```

### Step 4: Create Superuser
```bash
python manage.py createsuperuser
# Follow prompts to create admin user
```

### Step 5: Run Development Server
```bash
python manage.py runserver
```

Visit: `http://localhost:8000/`

## 🧪 Running Tests

```bash
# Run all tests
python manage.py test tests

# Run specific test files
python manage.py test tests.test_models
python manage.py test tests.test_views
```

## 🔑 API Authentication

### Getting a Token
1. **Via Djoser** (Recommended):
```bash
POST http://localhost:8000/auth/token/login/
Body: {
  "username": "your_username",
  "password": "your_password"
}
```

2. **Via DRF Token Auth**:
```bash
POST http://localhost:8000/restaurant/api-token-auth/
Body: {
  "username": "your_username",
  "password": "your_password"
}
```

### Using the Token
Include in request headers:
```
Authorization: Token <your_token_here>
```

## 📱 Using the APIs

### Register a New User
```bash
POST http://localhost:8000/auth/users/
Body: {
  "username": "newuser",
  "password": "secure_password",
  "email": "user@example.com"
}
```

### Add Menu Item
```bash
POST http://localhost:8000/restaurant/menu/
Body: {
  "Title": "Greek Salad",
  "Price": 12.99,
  "Inventory": 50
}
```

### Book a Table (Requires Token)
```bash
POST http://localhost:8000/restaurant/booking/tables/
Headers: {
  "Authorization": "Token <your_token>"
}
Body: {
  "Name": "John Doe",
  "No_of_guests": 4,
  "BookingDate": "2025-12-25T19:00:00Z"
}
```

## 🎨 Admin Panel

Access the Django admin panel at: `http://localhost:8000/admin/`

Features:
- Manage menu items
- View and manage bookings
- User management
- Token management

## 📄 Key Files to Submit

The main project folder is: **`littlelemon/`**

This folder contains:
- All source code (models, views, serializers, URLs)
- Database file (db.sqlite3)
- Templates and static files
- Test files
- Django configuration

**Note**: The `workspace/` folder is your virtual environment and should NOT be submitted. It's already in `.gitignore`.

## 🌐 Available URLs

- **Homepage**: `http://localhost:8000/`
- **Admin Panel**: `http://localhost:8000/admin/`
- **Menu API**: `http://localhost:8000/restaurant/menu/`
- **Booking API**: `http://localhost:8000/restaurant/booking/tables/`
- **User Registration**: `http://localhost:8000/auth/users/`
- **Login**: `http://localhost:8000/auth/token/login/`
- **Browsable API**: All endpoints accessible via web browser

## 👨‍💻 Development

### Project Settings
- Debug mode: Enabled (for development)
- Database: SQLite
- Static files: Served via Django dev server
- Authentication: Token-based

### Models
All models include `__str__()` methods for better representation in admin panel and shell.

## 📝 Notes

- Migration warnings about unapplied migrations are safe to ignore during initial development
- The browsable API provides a user-friendly interface for testing endpoints
- Token authentication is required only for the Booking API
- Menu API is publicly accessible (no authentication required)

## 🎓 Course Project

This project was built as part of the Meta Back-End Developer Capstone course, implementing:
- Django project and app structure
- Database models and migrations
- REST API development
- Authentication and authorization
- Unit testing
- Static file management

## 📞 Support

For issues or questions about the project, refer to the course materials or Django documentation.

---

**Built with ❤️ for Little Lemon Restaurant**
