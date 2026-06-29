# app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

# 直接导入路由，不通过 __init__.py 中转
from app.api.v1 import auth, chat, admin

app = FastAPI(title="AI学习陪练")

# CORS - 直接配置，不抽离
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由 - 直接 include
app.include_router(auth.router)
app.include_router(chat.router)
app.include_router(admin.router)

@app.get("/")
def root():
    return {"message": "AI学习陪练助手"}

# 静态文件（如果需要）
# app.mount("/static", StaticFiles(directory="static"), name="static")