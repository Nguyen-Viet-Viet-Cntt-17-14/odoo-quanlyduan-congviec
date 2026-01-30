# Sử dụng Python 3.10 như yêu cầu của dự án
FROM python:3.10-slim

# Cài đặt các thư viện hệ thống cần thiết cho Odoo
RUN apt-get update && apt-get install -y \
    build-essential \
    libxml2-dev \
    libxslt-dev \
    libldap2-dev \
    libsasl2-dev \
    libssl-dev \
    libffi-dev \
    libjpeg-dev \
    libpq-dev \
    zlib1g-dev \
    git \
    && rm -rf /var/lib/apt/lists/*

# Thiết lập thư mục làm việc
WORKDIR /app

# Copy file requirements và cài đặt thư viện Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy toàn bộ mã nguồn vào container
COPY . .

# Mở cổng 8069
EXPOSE 8069

# Lệnh mặc định khi khởi chạy container
CMD ["python3", "odoo-bin.py", "-c", "odoo.conf"]