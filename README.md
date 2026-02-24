# DjangoProject (联通资产管理平台示例)

一个基于 Django 的简单资产管理系统示例，包含：
- 登录/注销
- 部门管理
- 资产管理
- 员工管理

本仓库只包含源码，不包含任何生产环境账号密码或线上部署配置。

## 环境要求
- Python 3.8+（建议 3.10+）
- MySQL 8.x（或兼容 MySQL 的数据库）

## 本地运行（Windows / macOS / Linux）

### 1. 创建并激活虚拟环境
Windows（cmd）：
```bat
python -m venv .venv
.venv\Scripts\activate
```

macOS/Linux：
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. 安装依赖
```bash
pip install -U pip
pip install -r requirements.txt
```

### 3. 配置数据库与 Django 运行参数
本项目使用环境变量读取配置。推荐在项目根目录创建 `.env`（不会被提交到 GitHub）。

复制示例文件：
```bash
cp .env.example .env
```

然后编辑 `.env`，至少需要配置（示例）：
```ini
DJANGO_DEBUG=1
DJANGO_SECRET_KEY=dev-only-change-me

DJANGO_DB_ENGINE=mysql
DJANGO_DB_NAME=example2
DJANGO_DB_USER=root
DJANGO_DB_PASSWORD=your_password
DJANGO_DB_HOST=127.0.0.1
DJANGO_DB_PORT=3306
```

注意：
- 如果你不配置 `DJANGO_DB_*`，项目会回退到本地 `sqlite3`（`db.sqlite3`）用于开发。
- 生产环境不要使用 `DJANGO_DEBUG=1`，不要复用开发用的 `DJANGO_SECRET_KEY`。

### 4. 数据库迁移
```bash
python manage.py migrate
```

### 5. 启动服务
```bash
python manage.py runserver
```

浏览器打开：
- `http://127.0.0.1:8000/login/`

## 部署到公网（可选）
本仓库提供了一个参考部署文档（Ubuntu + Nginx + Gunicorn + systemd）：
- `deploy/README.md`

## 常见问题

### 1) 静态文件 404
开发环境下 Django 会自动提供 `/static/`；如果你改了 `STATIC_URL/STATICFILES_DIRS`，请确认模板里使用了：
```django
{% load static %}
<link rel="stylesheet" href="{% static '...' %}">
```

### 2) 提示有未应用的 migrations
执行：
```bash
python manage.py migrate
```

## 免责声明
该项目为学习/演示用途，请自行完善鉴权、安全与生产部署配置。

