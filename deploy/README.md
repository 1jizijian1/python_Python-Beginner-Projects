# Django 公网部署 (Nginx + Gunicorn + systemd + MySQL)

以下示例以 Ubuntu 为例，目录按需调整。

## 1) 系统依赖
- Python 3 + venv
- MySQL 8 (或使用云数据库)
- Nginx

## 2) 创建项目目录与虚拟环境
```bash
sudo mkdir -p /srv/django_project
sudo chown -R $USER:$USER /srv/django_project
cd /srv/django_project

python3 -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -r requirements.txt
```

## 3) 配置环境变量
把 `.env.example` 复制为 `.env`，填写域名与 MySQL 账号密码。

生产环境务必：
- `DJANGO_DEBUG=0`
- `DJANGO_SECRET_KEY` 设置为随机长字符串
- `DJANGO_ALLOWED_HOSTS` 设置为你的域名
- `DJANGO_CSRF_TRUSTED_ORIGINS` 设置为 `https://你的域名`
- MySQL 不要用 `root`，单独建一个最小权限账号

## 4) Django 初始化
```bash
source .venv/bin/activate
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py createsuperuser
```

## 5) Gunicorn systemd
把 `deploy/django-gunicorn.service.example` 改好后放到 `/etc/systemd/system/django-gunicorn.service`：
```bash
sudo systemctl daemon-reload
sudo systemctl enable --now django-gunicorn
sudo systemctl status django-gunicorn
```

## 6) Nginx 反代 + 静态文件
把 `deploy/nginx-django.conf.example` 改好后放到 `/etc/nginx/sites-available/django_project` 并启用：
```bash
sudo ln -sf /etc/nginx/sites-available/django_project /etc/nginx/sites-enabled/django_project
sudo nginx -t
sudo systemctl reload nginx
```

## 7) HTTPS
建议用 Let's Encrypt / Certbot 给域名开 HTTPS，然后把 `DJANGO_CSRF_TRUSTED_ORIGINS` 配成 `https://...`。
