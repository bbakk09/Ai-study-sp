from app.core.database import engine, Base
from app.models import user, knowledge, chat, stats  # 确保导入

print("正在创建数据库表...")
Base.metadata.create_all(bind=engine)
print("表创建成功！")
