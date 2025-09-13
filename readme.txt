```markdown
# 🚀 Complete FastAPI Learning Project

A comprehensive educational project for learning FastAPI with various parameters, HTTP methods, and API development best practices.

![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![GitHub](https://img.shields.io/badge/github-%23121011.svg?style=for-the-badge&logo=github&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-blue?style=for-the-badge)

## 📋 Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation & Setup](#installation--setup)
- [Running the Project](#running-the-project)
- [Testing the API](#testing-the-api)
- [Automatic Documentation](#automatic-documentation)
- [API Endpoints](#api-endpoints)
- [Learning Examples](#learning-examples)
- [Contributing](#contributing)
- [License](#license)

## 🌟 Features

- ✅ Path Parameters with advanced validation
- ✅ Query Parameters with various data types
- ✅ All HTTP methods (GET, POST, PUT, PATCH, DELETE)
- ✅ Modular structure with APIRouter
- ✅ Automatic Swagger and ReDoc documentation
- ✅ Advanced validation with Pydantic
- ✅ Enum support
- ✅ Standard error handling
- ✅ Complete test file for all endpoints

## 📁 Project Structure

```
fastapi-project/
├── .github/
│   └── workflows/
│       └── python-app.yml      # GitHub Actions CI/CD
├── main.py                     # Main application file
├── path_parameters.py          # Path parameters module
├── query_parameters.py         # Query parameters module
├── http_methods.py             # HTTP methods module
├── test_requests.http          # Complete test file
├── requirements.txt            # Dependencies list
├── .gitignore                  # Git ignore file
└── README.md                   # This file
```

## 🛠 Prerequisites

- Python 3.7 or higher
- pip (Python package manager)
- Git (for version control)

## 📦 Installation & Setup

### 1. Clone the project

```bash
git clone https://github.com/aminsmart-1994/fastapi-project.git
cd fastapi-project
```

### 2. Create virtual environment

```bash
# Create virtual environment
python -m venv fastapi_env

# Activate virtual environment
# Windows:
fastapi_env\Scripts\activate
# Linux/Mac:
source fastapi_env/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## 🚀 Running the Project

### Method 1: Simple execution

```bash
uvicorn main:app --reload
```

### Method 2: Run with specific host and port

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Method 3: Production mode

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

The API will be available at: `http://localhost:8000`

## 📡 Testing the API

### Method 1: Using test file (Recommended)

1. Open `test_requests.http` in VS Code
2. Install **REST Client** extension
3. Click **Send Request** above each section

### Method 2: Using curl

```bash
# Test root endpoint
curl http://127.0.0.1:8000/

# Test users endpoint
curl http://127.0.0.1:8000/api/v1/users/123

# Test with query parameters
curl "http://127.0.0.1:8000/api/v1/items/?skip=10&limit=5"
```

### Method 3: Using browser

```
http://127.0.0.1:8000/api/v1/users/123
```

## 📚 Automatic Documentation

The project automatically generates complete documentation:

### Swagger UI (Interactive)
```
http://127.0.0.1:8000/docs
```

### ReDoc (Beautiful documentation)
```
http://127.0.0.1:8000/redoc
```

## 🔌 API Endpoints

### Core Endpoints
- `GET /` - Home page
- `GET /info` - API information

### Path Parameters (`/api/v1`)
- `GET /users/{user_id}` - Get user by ID
- `GET /users/{user_id}/posts/{post_id}` - Get user post
- `GET /models/{model_name}` - Get model (with Enum)
- `GET /items/{item_id}` - Item with optional query
- `GET /files/{file_path:path}` - File path handling

### Query Parameters (`/api/v1`)
- `GET /items/` - List items with pagination
- `GET /users/` - Filter users
- `GET /products/` - Filter products with boolean
- `GET /users/{user_id}/orders/` - User orders with filters

### HTTP Methods (`/api/v1`)
- `GET /users/` - List all users
- `GET /users/{user_id}` - Get specific user
- `POST /users/` - Create new user
- `PUT /users/{user_id}` - Full user update
- `PATCH /users/{user_id}` - Partial user update
- `DELETE /users/{user_id}` - Delete user

## 🎓 Learning Examples

### Path Parameters with Validation
```python
@app.get("/users/{user_id}")
async def get_user(user_id: int = Path(..., gt=0)):
    return {"user_id": user_id}
```

### Query Parameters with Default Values
```python
@app.get("/items/")
async def read_items(skip: int = 0, limit: int = 10):
    return {"skip": skip, "limit": limit}
```

### Enum for Fixed Values
```python
class ModelName(str, Enum):
    alexnet = "alexnet"
    resnet = "resnet"
    lenet = "lenet"
```

### Pydantic Models for Request Body
```python
class User(BaseModel):
    name: str
    email: str
    age: Optional[int] = None
```

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. Fork the project
2. Create a new branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Setup

```bash
# Install development dependencies
pip install -r requirements.txt

# Run tests
uvicorn main:app --reload &
sleep 3
curl http://localhost:8000/ | grep "Hello world"
```

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👥 Contributors

<a href="https://github.com/aminsmart-1994/fastapi-project/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=aminsmart-1994/fastapi-project" />
</a>

## 📞 Support

If you have any questions or encounter issues:

1. Create a new Issue on GitHub
2. Email: your-email@example.com

## 🔗 Useful Links

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Pydantic Documentation](https://pydantic-docs.helpmanual.io/)
- [Uvicorn Documentation](https://www.uvicorn.org/)
- [REST Client Extension](https://marketplace.visualstudio.com/items?itemName=humao.rest-client)

---

**⭐ If you find this project useful, please give it a star!**

![GitHub Stars](https://img.shields.io/github/stars/aminsmart-1994/fastapi-project?style=social)
![GitHub Forks](https://img.shields.io/github/forks/aminsmart-1994/fastapi-project?style=social)
![GitHub Issues](https://img.shields.io/github/issues/aminsmart-1994/fastapi-project)
```

This README file includes:

1. **Professional badges** for technologies used
2. **Comprehensive table of contents**
3. **Detailed installation instructions**
4. **Multiple running methods**
5. **Complete testing guide**
6. **API endpoints documentation**
7. **Learning examples with code snippets**
8. **Contribution guidelines**
9. **License information**
10. **Support channels**
11. **Useful links**

The file is written in clear, professional English and follows GitHub best practices for open-source projects.