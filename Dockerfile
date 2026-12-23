FROM python:3.10-slim-bullseye

RUN apt-get update && apt-get install -y \
    git \
    ffmpeg \
    libwebp-dev \
    libjpeg-dev \
    zlib1g-dev \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY . .

RUN pip install --no-cache-dir -U pip
RUN pip install --no-cache-dir -r requirements.txt

CMD ["python3", "-m", "zira"]
