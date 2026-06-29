# app/services/deepseek_service.py
import os
from openai import OpenAI
from dotenv import load_dotenv

# 加载 .env 文件中的环境变量
load_dotenv()

# 从环境变量读取 API Key
API_KEY = os.getenv("DEEPSEEK_API_KEY")
if not API_KEY:
    raise RuntimeError("请设置 DEEPSEEK_API_KEY 环境变量（在 .env 文件中）")

# 初始化 DeepSeek 客户端
client = OpenAI(
    api_key=API_KEY,
    base_url="https://api.deepseek.com"
)

async def stream_chat(question: str, system_prompt: str = None):
    """流式调用 DeepSeek API"""
    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": question})

    try:
        stream = client.chat.completions.create(
            model="deepseek-v4-flash",
            messages=messages,
            stream=True,
            max_tokens=4096,
            temperature=0.7,
        )
        for chunk in stream:
            if chunk.choices and chunk.choices[0].delta.content:
                yield chunk.choices[0].delta.content
    except Exception as e:
        yield f"❌ 服务暂不可用: {e}"