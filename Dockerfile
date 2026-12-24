FROM python:3.11-slim-bookworm
RUN apt-get update && apt-get install -y --no-install-recommends \
    git \
    ffmpeg \
    gcc \
    python3-dev \
    libpq-dev \
    imagemagick \
&& rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir -U pip
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install --no-cache-dir heroku3 six requests urllib3 python-dotenv validators gitpython pillow aiohttp beautifulsoup4 sqlalchemy psycopg2-binary pytz
RUN touch cinemagoer.db
CMD ["python3", "-m", "zira"]
