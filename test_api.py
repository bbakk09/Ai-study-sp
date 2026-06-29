import os
from dotenv import load_dotenv

# 指定加载 deepseek_api.env 文件
load_dotenv("deepseek_api.env")

print(os.getenv("DEEPSEEK_API_KEY"))
