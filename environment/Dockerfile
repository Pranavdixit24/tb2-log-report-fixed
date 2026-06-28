FROM python:3.12-slim@sha256:e1df27f561b28b5a6e70e9d28af30ab0ead9fac29d20e39bf671bb2d7ef508dc

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log
