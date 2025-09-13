from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional

router = APIRouter(prefix="/api/v1", tags=["HTTP Methods"])

# مدل داده برای درخواست‌ها
class User(BaseModel):
    name: str
    email: str
    age: Optional[int] = None

class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    age: Optional[int] = None

# شبیه‌سازی دیتابیس
fake_users_db = {}

# GET - خواندن داده
@router.get("/users/{user_id}")
async def get_user(user_id: int):
    if user_id in fake_users_db:
        return {"user": fake_users_db[user_id]}
    return {"error": "کاربر یافت نشد"}

# GET - لیست کاربران
@router.get("/users/")
async def list_users():
    return {"users": list(fake_users_db.values())}

# POST - ایجاد کاربر جدید
@router.post("/users/")
async def create_user(user: User):
    user_id = len(fake_users_db) + 1
    fake_users_db[user_id] = user.dict()
    fake_users_db[user_id]["id"] = user_id
    
    return {
        "message": "کاربر با موفقیت ایجاد شد",
        "user": fake_users_db[user_id]
    }

# PUT - به‌روزرسانی کامل
@router.put("/users/{user_id}")
async def update_user(user_id: int, user: User):
    if user_id not in fake_users_db:
        return {"error": "کاربر یافت نشد"}
    
    fake_users_db[user_id] = user.dict()
    fake_users_db[user_id]["id"] = user_id
    
    return {
        "message": "کاربر به‌روزرسانی شد",
        "user": fake_users_db[user_id]
    }

# PATCH - به‌روزرسانی جزئی
@router.patch("/users/{user_id}")
async def partial_update_user(user_id: int, user_update: UserUpdate):
    if user_id not in fake_users_db:
        return {"error": "کاربر یافت نشد"}
    
    # فقط فیلدهای ارسال شده را به‌روزرسانی می‌کند
    update_data = user_update.dict(exclude_unset=True)
    fake_users_db[user_id].update(update_data)
    
    return {
        "message": "کاربر به‌روزرسانی شد",
        "user": fake_users_db[user_id]
    }

# DELETE - حذف کاربر
@router.delete("/users/{user_id}")
async def delete_user(user_id: int):
    if user_id not in fake_users_db:
        return {"error": "کاربر یافت نشد"}
    
    deleted_user = fake_users_db.pop(user_id)
    return {
        "message": "کاربر حذف شد",
        "deleted_user": deleted_user
    }