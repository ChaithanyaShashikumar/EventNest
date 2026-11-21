FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# run as a normal user, the sqlite file lives in /app/instance
RUN useradd -m eventnest && mkdir -p /app/instance && chown -R eventnest /app
USER eventnest

EXPOSE 5000

HEALTHCHECK --interval=30s --timeout=5s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')" || exit 1

# --preload so the tables are created once, not by every worker
CMD ["gunicorn", "--preload", "-w", "2", "-b", "0.0.0.0:5000", "run:app"]
