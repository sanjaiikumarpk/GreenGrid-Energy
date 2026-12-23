FROM python:3.10-slim-trixie

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    FLASK_HOST=0.0.0.0 \
    FLASK_PORT=5000

WORKDIR /app

RUN apt-get update \
    && apt-get upgrade -y \
    && apt-get dist-upgrade -y \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt ./
RUN python -m pip install --no-cache-dir --upgrade pip \
    && python -m pip install --no-cache-dir setuptools==84.1.0 wheel==0.46.3 \
    && python -m pip install --no-cache-dir -r requirements.txt

COPY app ./app
COPY run.py ./run.py

RUN addgroup --system greengrid && adduser --system --ingroup greengrid greengrid \
    && mkdir -p /app/logs && chown -R greengrid:greengrid /app

USER greengrid

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "1", "--timeout", "30", "--access-logfile", "-", "--error-logfile", "-", "run:app"]
