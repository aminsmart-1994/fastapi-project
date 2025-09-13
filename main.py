from fastapi import FastAPI
from path_parameters import router as path_router
from query_parameters import router as query_router
from http_methods import router as http_router

app = FastAPI(title="API کامل FastAPI", version="1.0.0")

# اضافه کردن همه routers
app.include_router(path_router)
app.include_router(query_router)
app.include_router(http_router)

# صفحه اصلی
@app.get("/")
async def root():
    return {
        "message": "خوش آمدید به API کامل FastAPI",
        "version": "1.0.0",
        "endpoints_groups": [
            "/api/v1 - Path Parameters",
            "/api/v1 - Query Parameters", 
            "/api/v1 - HTTP Methods"
        ],
        "docs": "/docs"
    }

@app.get("/info")
async def api_info():
    return {
        "app_name": "Complete FastAPI App",
        "version": "1.0.0",
        "description": "یک API کامل با تمام ویژگی‌های FastAPI"
    }