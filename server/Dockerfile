FROM python:3.11-slim
WORKDIR /app
ENV PYTHONUNBUFFERED=1
COPY server.py manifest.json ./
COPY segments_360p ./segments_360p
COPY segments_720p ./segments_720p
CMD ["python", "server.py"]
