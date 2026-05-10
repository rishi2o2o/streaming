FROM python:3.11-slim
WORKDIR /app
ENV PYTHONUNBUFFERED=1
COPY server.py .
COPY segments ./segments
CMD ["python", "server.py"]
