好的，给你一份完整的 `README.md` 文件，复制即可使用：

```markdown
# AI学习陪练助手

基于 DeepSeek API + FastAPI 构建的智能学习陪练系统，支持流式对话、知识图谱诊断、双主题切换。

## 功能特性

- 🤖 **AI 智能对话**：基于 DeepSeek 大模型，流式输出，打字机效果
- 🧠 **知识图谱诊断**：动态追踪知识点掌握度，自动更新薄弱点
- 🎨 **双主题切换**：青春版 / 效率版，一键切换
- 📊 **管理后台**：用户管理、知识图谱总览、对话记录
- 🔐 **用户认证**：注册登录 + bcrypt 加密

## 技术栈

- **后端**：Python 3.10+ / FastAPI / SQLAlchemy / MySQL
- **前端**：原生 HTML / CSS / JavaScript（无框架）
- **AI**：DeepSeek API（兼容 OpenAI SDK）

## 快速启动

### 1. 克隆项目
```bash
git clone https://github.com/你的用户名/Ai_sp.git
cd Ai_sp
```

### 2. 创建虚拟环境
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 3. 安装依赖
```bash
pip install -r requirements.txt
```

### 4. 配置环境变量
复制 `.env.example` 为 `.env`，填入你的配置：

```env
DEEPSEEK_API_KEY=sk-你的密钥
DATABASE_URL=mysql+pymysql://root:密码@localhost:3306/ai_sp
```

### 5. 初始化数据库
```bash
python init_db.py
```

### 6. 启动服务
```bash
# 后端
uvicorn app.main:app --reload --port 8000

# 前端（另开终端）
cd frontend && python -m http.server 5500
```

访问：http://localhost:5500

## 项目结构

```
Ai_sp/
├── app/
│   ├── api/v1/       # API 路由
│   ├── core/         # 数据库配置
│   ├── models/       # 数据模型
│   └── services/     # 业务逻辑
├── frontend/         # 前端静态文件
├── uploads/          # 上传文件
├── .env              # 环境变量（不提交）
└── requirements.txt  # 依赖清单
```

## 注意事项

- 请勿将 `.env` 文件提交到 GitHub
- 确保 MySQL 数据库已创建 `ai_sp` 数据库
- DeepSeek API Key 需要自行申请

## 许可证

MIT
```