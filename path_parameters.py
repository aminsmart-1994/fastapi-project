from fastapi import APIRouter, Path, Query
from enum import Enum
from typing import Optional

router = APIRouter(prefix="/api/v1", tags=["Path Parameters"])

# Path parameter ساده با validation پیشرفته
@router.get("/users/{user_id}")
async def get_user(user_id: int = Path(..., gt=0, description="شناسه کاربر باید عددی مثبت باشد")):
    return {"user_id": user_id, "message": f"کاربر با ID {user_id}"}

# چند path parameter با validation
@router.get("/users/{user_id}/posts/{post_id}")
async def get_user_post(
    user_id: int = Path(..., gt=0, description="شناسه کاربر"),
    post_id: int = Path(..., gt=0, description="شناسه پست")
):
    return {
        "user_id": user_id, 
        "post_id": post_id,
        "message": f"پست {post_id} کاربر {user_id}"
    }

# استفاده از Enum با توضیحات بیشتر
class ModelName(str, Enum):
    alexnet = "alexnet"
    resnet = "resnet"
    lenet = "lenet"

@router.get("/models/{model_name}")
async def get_model(model_name: ModelName):
    model_messages = {
        ModelName.alexnet: "Deep Learning با Alexnet!",
        ModelName.resnet: "مدل ResNet عالیه!",
        ModelName.lenet: "LeCNN - سبک و سریع"
    }
    
    return {
        "model_name": model_name,
        "message": model_messages.get(model_name, "مدل ناشناخته")
    }

# Path parameter با query parameters و validation پیشرفته
@router.get("/items/{item_id}")
async def read_item(
    item_id: str = Path(..., min_length=1, max_length=50, description="شناسه آیتم"),
    q: Optional[str] = Query(None, max_length=20, description="پارامتر جستجو"),
    short: bool = Query(False, description="نمایش خلاصه")
):
    result = {"item_id": item_id}
    
    if q:
        result["q"] = q
    if short:
        result["short"] = True
        result["message"] = "نمایش خلاصه اطلاعات"
    
    return result

# پارامترهای مسیر با regex
@router.get("/files/{file_path:path}")
async def read_file(file_path: str):
    return {"file_path": file_path, "message": "مسیر فایل دریافت شد"}