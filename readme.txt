# 🚀 Complete FastAPI Project - آموزش جامع

یک پروژه آموزشی کامل برای یادگیری FastAPI با انواع پارامترها، متدهای HTTP و بهترین روش‌های توسعه API.

![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![GitHub](https://img.shields.io/badge/github-%23121011.svg?style=for-the-badge&logo=github&logoColor=white)

## 📋 فهرست مطالب

- [ویژگی‌های پروژه](#ویژگی‌های-پروژه)
- [ساختار پروژه](#ساختار-پروژه)
- [پیش‌نیازها](#پیشنیازها)
- [نصب و راه‌اندازی](#نصب-و-راهاندازی)
- [اجرای پروژه](#اجرای-پروژه)
- [تست API](#تست-api)
- [مستندات خودکار](#مستندات-خودکار)
- [Endpoints](#endpoints)
- [مثال‌های آموزشی](#مثالهای-آموزشی)
- [نحوه مشارکت](#نحوه-مشارکت)

## 🌟 ویژگی‌های پروژه

- ✅ پشتیبانی از Path Parameters با validation پیشرفته
- ✅ Query Parameters با انواع داده‌های مختلف
- ✅ تمام متدهای HTTP (GET, POST, PUT, PATCH, DELETE)
- ✅ ساختار ماژولار با APIRouter
- ✅ مستندات خودکار Swagger و ReDoc
- ✅ validation پیشرفته با Pydantic
- ✅ پشتیبانی از Enum
- ✅ مدیریت خطاهای استاندارد
- ✅ فایل تست کامل برای تمام endpoints

## 📁 ساختار پروژه

```
fastapi-project/
├── .github/
│   └── workflows/
│       └── python-app.yml      # GitHub Actions CI/CD
├── fastapi_env/                # محیط مجازی Python (در gitignore است)
├── main.py                     # فایل اصلی و نقطه ورود
├── path_parameters.py          # ماژول پارامترهای مسیر
├── query_parameters.py         # ماژول پارامترهای query
├── http_methods.py             # ماژول متدهای HTTP
├── test_requests.http          # فایل تست کامل endpoints
├── requirements.txt            # لیست dependencies
├── .gitignore                  # فایل ignore برای Git
└── README.md                   # این فایل
```

## 🛠 پیش‌نیازها

- Python 3.7 یا بالاتر
- pip (مدیریت پکیج‌های پایتون)
- Git (برای کنترل نسخه)

## 📦 نصب و راه‌اندازی

### 1. کلون کردن پروژه

```bash
git clone https://github.com/your-username/fastapi-project.git
cd fastapi-project
```

### 2. ایجاد محیط مجازی

```bash
# ایجاد محیط مجازی
python -m venv fastapi_env

# فعال کردن محیط مجازی
# ویندوز:
fastapi_env\Scripts\activate
# لینوکس/Mac:
source fastapi_env/bin/activate
```

### 3. نصب dependencies

```bash
pip install -r requirements.txt
```

## 🚀 اجرای پروژه

### روش 1: اجرای ساده

```bash
uvicorn main:app --reload
```

### روش 2: اجرا با host و port مشخص

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### روش 3: اجرا در حالت production

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

## 📡 تست API

### روش 1: استفاده از فایل تست (پیشنهادی)

1. فایل `test_requests.http` را در VS Code باز کنید
2. Extension **REST Client** را نصب کنید
3. روی دکمه **Send Request** بالای هر بخش کلیک کنید

### روش 2: استفاده از curl

```bash
# تست صفحه اصلی
curl http://127.0.0.1:8000/

# تست کاربران
curl http://127.0.0.1:8000/api/v1/users/123

# تست با query parameters
curl "http://127.0.0.1:8000/api/v1/items/?skip=10&limit=5"
```

### روش 3: استفاده از مرورگر

```
http://127.0.0.1:8000/api/v1/users/123
```

## 📚 مستندات خودکار

پروژه به صورت خودکار مستندات کامل تولید می‌کند:

### Swagger UI (تعاملی)
```
http://127.0.0.1:8000/docs
```

### ReDoc (مستندات زیبا)
```
http://127.0.0.1:8000/redoc
```

## 🔌 Endpoints

### اصلی
- `GET /` - صفحه اصلی
- `GET /info` - اطلاعات API

### Path Parameters (`/api/v1`)
- `GET /users/{user_id}` - دریافت کاربر با ID
- `GET /users/{user_id}/posts/{post_id}` - دریافت پست کاربر
- `GET /models/{model_name}` - دریافت مدل (با Enum)
- `GET /items/{item_id}` - آیتم با query اختیاری
- `GET /files/{file_path:path}` - مدیریت مسیر فایل

### Query Parameters (`/api/v1`)
- `GET /items/` - لیست آیتم‌ها با pagination
- `GET /users/` - فیلتر کاربران
- `GET /products/` - فیلتر محصولات با boolean
- `GET /users/{user_id}/orders/` - سفارشات کاربر با فیلتر

### HTTP Methods (`/api/v1`)
- `GET /users/` - لیست همه کاربران
- `GET /users/{user_id}` - دریافت کاربر خاص
- `POST /users/` - ایجاد کاربر جدید
- `PUT /users/{user_id}` - به‌روزرسانی کامل کاربر
- `PATCH /users/{user_id}` - به‌روزرسانی جزئی کاربر
- `DELETE /users/{user_id}` - حذف کاربر

## 🎓 مثال‌های آموزشی

### Path Parameters با Validation
```python
@app.get("/users/{user_id}")
async def get_user(user_id: int = Path(..., gt=0)):
    return {"user_id": user_id}
```

### Query Parameters با مقادیر پیش‌فرض
```python
@app.get("/items/")
async def read_items(skip: int = 0, limit: int = 10):
    return {"skip": skip, "limit": limit}
```

### Enum برای مقادیر ثابت
```python
class ModelName(str, Enum):
    alexnet = "alexnet"
    resnet = "resnet"
    lenet = "lenet"
```

### مدل‌های Pydantic برای Request Body
```python
class User(BaseModel):
    name: str
    email: str
    age: Optional[int] = None
```

## 🤝 نحوه مشارکت

1. پروژه را Fork کنید
2. Branch جدید ایجاد کنید (`git checkout -b feature/amazing-feature`)
3. تغییرات را Commit کنید (`git commit -m 'Add some amazing feature'`)
4. تغییرات را به Branch خود Push کنید (`git push origin feature/amazing-feature`)
5. یک Pull Request ایجاد کنید



## 📞 پشتیبانی

اگر سوالی دارید یا با مشکلی مواجه شدید:

1. Issue جدید در GitHub ایجاد کنید


**⭐ اگر این پروژه برای شما مفید بود، آن را ستاره دهید!**

![GitHub Stars](https://img.shields.io/github/stars/your-username/fastapi-project?style=social)
![GitHub Forks](https://img.shields.io/github/forks/your-username/fastapi-project?style=social)
![GitHub Issues](https://img.shields.io/github/issues/your-username/fastapi-project)

## 🔗 لینک‌های مفید

- [مستندات FastAPI](https://fastapi.tiangolo.com/)
- [مستندات Pydantic](https://pydantic-docs.helpmanual.io/)
- [مستندات Uvicorn](https://www.uvicorn.org/)
```

## فایل‌های اضافی که نیاز داری:

### 1. فایل `.gitignore`

```gitignore
# Environments
fastapi_env/
.env
.venv/
env/
venv/
ENV/
env.bak/
venv.bak/

# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg
MANIFEST

# Database
*.db
*.sqlite3

# Logs
*.log
logs/

# OS
.DS_Store
Thumbs.db

# IDE
.vscode/
.idea/
*.swp
*.swo

# Coverage
.coverage
htmlcov/
.coverage.*
```

### 2. فایل `requirements.txt`

```txt
fastapi==0.104.1
uvicorn[standard]==0.24.0
pydantic==2.5.0
```

### 3. فایل GitHub Actions (`.github/workflows/python-app.yml`)

```yaml
name: Python FastAPI CI

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest

    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python 3.9
      uses: actions/setup-python@v3
      with:
        python-version: 3.9
        
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt
        
    - name: Lint with flake8
      run: |
        pip install flake8
        flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics
        
    - name: Test with Uvicorn
      run: |
        uvicorn main:app --host 0.0.0.0 --port 8000 &
        sleep 5
        curl -f http://localhost:8000/ || exit 1
```

## دستورات برای قرار دادن در گیتهاب:

```bash
# Initialize git
git init

# Add all files
git add .

# Commit changes
git commit -m "Initial commit: Complete FastAPI project with examples"

# Add remote origin (replace with your GitHub URL)
git remote add origin https://github.com/your-username/fastapi-project.git

# Push to main branch
git branch -M main
git push -u origin main
```

این پروژه کامل آماده قرارگیری در GitHub است و شامل تمامی فایل‌های لازم، مستندات و پیکربندی CI/CD می‌باشد.