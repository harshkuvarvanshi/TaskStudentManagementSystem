FROM python:3.11-slim

WORKDIR /app

COPY app.py .
COPY tasks.json .

RUN chmod 644 tasks.json

CMD ["python", "app.py"]
