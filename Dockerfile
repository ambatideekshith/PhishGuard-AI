FROM python:3.12

WORKDIR /app


# Install system dependencies for QR scanner
RUN apt-get update && apt-get install -y \
    libzbar0 \
    zbar-tools \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*


COPY requirements.txt .


RUN pip install --no-cache-dir -r requirements.txt


COPY . .


CMD ["python","app.py"]
