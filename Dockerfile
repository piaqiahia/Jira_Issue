FROM python:3.9-slim

# 设置工作目录
WORKDIR /app

# 复制依赖文件并安装（利用 Docker 缓存）
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt -i https://mirrors.tuna.tsinghua.edu.cn/pypi/web/simple

# 复制应用代码（由 docker-compose volume 覆盖，这里可选）
COPY . .

# 确保日志不缓冲
ENV PYTHONUNBUFFERED=1