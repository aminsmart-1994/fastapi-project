from fastapi import APIRouter, Query
from typing import Optional

router = APIRouter(prefix="/api/v1", tags=["Query Parameters"])

# Query parameter اختیاری
@router.get("/items/")
async def read_items(skip: int = 0, limit: int = 10):
    return {
        "skip": skip, 
        "limit": limit,
        "message": f"نمایش آیتم‌ها از {skip} تا {skip + limit}"
    }

# Query parameter با Optional
@router.get("/users/")
async def read_users(
    age: Optional[int] = None, 
    city: Optional[str] = None
):
    filters = {}
    if age:
        filters["age"] = age
    if city:
        filters["city"] = city
    
    return {
        "filters": filters,
        "message": "جستجو در کاربران"
    }

# Boolean query parameter
@router.get("/products/")
async def get_products(
    in_stock: bool = False,
    on_sale: bool = False
):
    return {
        "in_stock": in_stock,
        "on_sale": on_sale,
        "message": "فیلتر محصولات"
    }

# ترکیب Path و Query
@router.get("/users/{user_id}/orders/")
async def get_user_orders(
    user_id: int,
    status: str = "all",
    page: int = 1,
    per_page: int = 20
):
    return {
        "user_id": user_id,
        "status": status,
        "page": page,
        "per_page": per_page,
        "message": f"سفارشات کاربر {user_id}"
    }