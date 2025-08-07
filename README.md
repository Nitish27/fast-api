# FastAPI CRUD Boilerplate - Modular Architecture

A comprehensive, modular CRUD (Create, Read, Update, Delete) boilerplate application built with FastAPI and PostgreSQL, featuring a clean architecture and best practices.

## ✨ Features

- **🏗️ Modular Architecture** - Clean separation of concerns with layers
- **⚡ FastAPI** - Modern, fast web framework for building APIs
- **🐘 PostgreSQL** - Powerful, open source object-relational database
- **🔧 SQLAlchemy** - Python SQL toolkit and Object-Relational Mapping (ORM)
- **✅ Pydantic** - Data validation and settings management using Python type hints
- **🔄 Alembic** - Database migration tool (ready to use)
- **🌐 CORS** - Cross-Origin Resource Sharing support
- **📚 Auto Documentation** - Interactive API docs with Swagger UI
- **⚙️ Configuration Management** - Centralized settings with environment variables
- **🧪 Service Layer** - Business logic separated from API endpoints
- **🎯 Custom Exceptions** - Proper error handling and responses
- **🔒 Type Safety** - Full type hints throughout the codebase

## 📁 Project Structure

```
fast-api/
├── app/
│   ├── __init__.py
│   ├── main.py                    # FastAPI application entry point
│   ├── api/                       # API layer
│   │   └── v1/
│   │       ├── api.py            # API router configuration
│   │       └── endpoints/        # API endpoints
│   │           ├── users.py      # User endpoints
│   │           ├── items.py      # Item endpoints
│   │           └── system.py     # System endpoints
│   ├── core/                     # Core functionality
│   │   ├── config.py            # Configuration management
│   │   ├── database.py          # Database configuration
│   │   ├── dependencies.py      # Dependency injection
│   │   └── exceptions.py        # Custom exceptions
│   ├── models/                   # Database models
│   │   ├── user.py              # User model
│   │   └── item.py              # Item model
│   ├── schemas/                  # Pydantic schemas
│   │   ├── common.py            # Common schemas
│   │   ├── user.py              # User schemas
│   │   └── item.py              # Item schemas
│   └── services/                 # Business logic layer
│       ├── base.py              # Base service class
│       ├── user_service.py      # User business logic
│       └── item_service.py      # Item business logic
├── scripts/                      # Setup scripts
│   ├── activate.sh              # Unix/Linux activation script
│   └── activate.bat             # Windows activation script
├── requirements.txt              # Python dependencies
├── setup.py                     # Automated setup script
├── create_database.py           # Database setup script
├── run.py                      # Application runner
└── README.md
```

## 🚀 Quick Setup

### Option 1: Automated Setup (Recommended)

```bash
# Run the automated setup script
python setup.py
```

### Option 2: Manual Setup

#### 1. Create Virtual Environment

```bash
# Create virtual environment
python3 -m venv venv

# Activate it
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate
```

#### 2. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

#### 3. Environment Configuration

Create a `.env` file:

```bash
DB_CONNECTION=pgsql
DB_HOST=127.0.0.1
DB_PORT=5432
DB_DATABASE=
DB_USERNAME=
DB_PASSWORD=your_password_here

ENVIRONMENT=development
DEBUG=true
HOST=0.0.0.0
PORT=8000
```

#### 4. Setup Database

```bash
python create_database.py
```

#### 5. Seed Database (Optional)

```bash
python seed_data.py --small  # Creates small dataset (10 users, 25 items)
```

#### 6. Run Application

```bash
python run.py
```

### Option 3: Using Helper Scripts

#### Unix/Linux/macOS:
```bash
source scripts/activate.sh
```

#### Windows:
```cmd
scripts\activate.bat
```

## 🔗 API Access Points

- **Application**: http://localhost:8000
- **Interactive API Docs**: http://localhost:8000/docs
- **ReDoc Documentation**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/api/v1/health
- **Statistics**: http://localhost:8000/api/v1/stats

## 📋 API Endpoints

### 👥 Users (`/api/v1/users/`)

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/` | Create a new user |
| GET | `/` | Get all users (with pagination) |
| GET | `/{user_id}` | Get user by ID |
| GET | `/email/{email}` | Get user by email |
| GET | `/username/{username}` | Get user by username |
| PUT | `/{user_id}` | Update user |
| DELETE | `/{user_id}` | Delete user |

### 📦 Items (`/api/v1/items/`)

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/` | Create a new item |
| GET | `/` | Get all items (with filters) |
| GET | `/search` | Search items by text |
| GET | `/{item_id}` | Get item by ID |
| PUT | `/{item_id}` | Update item |
| PATCH | `/{item_id}/toggle-availability` | Toggle item availability |
| DELETE | `/{item_id}` | Delete item |

### 🔧 System (`/api/v1/`)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Welcome message |
| GET | `/health` | Health check with DB connectivity |
| GET | `/stats` | Application statistics |

## 🏗️ Architecture Overview

### Layered Architecture

1. **API Layer** (`app/api/`): Handles HTTP requests and responses
2. **Service Layer** (`app/services/`): Contains business logic
3. **Data Layer** (`app/models/`): Database models and relationships
4. **Core Layer** (`app/core/`): Configuration, database, and utilities

### Key Components

- **Configuration Management**: Centralized settings using Pydantic Settings
- **Service Pattern**: Business logic separated from API endpoints
- **Repository Pattern**: Implemented through base service class
- **Dependency Injection**: Clean dependency management
- **Custom Exceptions**: Proper error handling and HTTP responses

## 🌱 Data Seeding

The application includes a comprehensive data seeder to populate your database with realistic fake data.

### Seeding Options

```bash
# Quick setup with small dataset
python seed_data.py --small

# Default dataset
python seed_data.py  # Creates 50 users + 100 items

# Large dataset
python seed_data.py --large  # Creates 200 users + 500 items

# Clear existing data and seed fresh
python seed_data.py --clear

# Quiet mode (less output)
python seed_data.py --quiet

# Custom amounts
python seed_data.py --users 25 --items 50

# Skip demo data (only random data)
python seed_data.py --no-demo
```

### What Gets Created

**Demo Data (Always Created):**
- **Users**: `john.doe`, `jane.smith`, `bob.wilson`, `admin`
- **Items**: MacBook Pro, Headphones, Office Chair, Webcam, Python Book

**Random Data:**
- **Users**: Realistic names, emails, and usernames with varied activity status
- **Items**: Products across multiple categories:
  - 📱 **Electronics**: Laptops, smartphones, headphones, cameras
  - 👔 **Clothing**: Shirts, pants, shoes, accessories  
  - 🏠 **Home & Garden**: Furniture, appliances, decor
  - 🏃 **Sports & Outdoors**: Fitness equipment, outdoor gear
  - 📚 **Books & Media**: Books, magazines, games, music

### Seeder Features

- **Realistic Data**: Uses Faker library for authentic fake data
- **Smart Pricing**: Category-appropriate price ranges
- **Variety**: Multiple brands, adjectives, and descriptions
- **Relationships**: Proper foreign key handling
- **Validation**: Uses existing service layer for proper validation
- **Flexible**: Command-line options for different scenarios

## 💡 Usage Examples

### Create a User
```bash
curl -X POST "http://localhost:8000/api/v1/users/" \
     -H "Content-Type: application/json" \
     -d '{
       "email": "user@example.com",
       "username": "johndoe",
       "full_name": "John Doe",
       "is_active": true
     }'
```

### Search Items
```bash
curl "http://localhost:8000/api/v1/items/search?q=laptop&skip=0&limit=10"
```

### Get Statistics
```bash
curl "http://localhost:8000/api/v1/stats"
# Returns: {"users": {"total": 14, "active": 11}, "items": {"total": 30, "available": 22}}
```

### Search Products
```bash
curl "http://localhost:8000/api/v1/items/search?q=laptop"
```

### Filter Items by Price Range
```bash
curl "http://localhost:8000/api/v1/items/?min_price=1000&max_price=5000"
```

## 🛠️ Development

### Project Guidelines

1. **Models**: Database models go in `app/models/`
2. **Schemas**: Pydantic models go in `app/schemas/`
3. **Services**: Business logic goes in `app/services/`
4. **Endpoints**: API routes go in `app/api/v1/endpoints/`
5. **Configuration**: Settings go in `app/core/config.py`

### Adding New Features

1. **Create Model**: Add to `app/models/`
2. **Create Schema**: Add to `app/schemas/`
3. **Create Service**: Extend base service in `app/services/`
4. **Create Endpoints**: Add routes in `app/api/v1/endpoints/`
5. **Register Router**: Add to `app/api/v1/api.py`

### Database Migrations (Optional)

```bash
# Initialize Alembic (if not done)
alembic init alembic

# Create migration
alembic revision --autogenerate -m "Add new feature"

# Apply migration
alembic upgrade head
```

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DB_HOST` | Database host | `127.0.0.1` |
| `DB_PORT` | Database port | `5432` |
| `DB_DATABASE` | Database name | `testapi` |
| `DB_USERNAME` | Database username | `nitish` |
| `DB_PASSWORD` | Database password | `` |
| `ENVIRONMENT` | Environment mode | `development` |
| `DEBUG` | Debug mode | `true` |
| `HOST` | Server host | `0.0.0.0` |
| `PORT` | Server port | `8000` |

## 🧪 Testing

The application includes built-in health checks and statistics endpoints for monitoring:

```bash
# Health check
curl http://localhost:8000/api/v1/health

# Application statistics
curl http://localhost:8000/api/v1/stats
```

## 🚀 Production Deployment

1. Set `ENVIRONMENT=production` in your `.env`
2. Configure proper CORS origins in `app/core/config.py`
3. Use a production WSGI server like Gunicorn:
   ```bash
   pip install gunicorn
   gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker
   ```
4. Set up proper database connection pooling
5. Implement logging and monitoring
6. Set up database backups

## 🤝 Contributing

1. Follow the existing code structure
2. Add type hints to all functions
3. Update schemas when changing models
4. Update documentation for new endpoints
5. Test your changes

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

---

**Built with ❤️ using FastAPI, SQLAlchemy, and PostgreSQL**