FROM python:3.12-slim
WORKDIR /app
COPY remote.py .
RUN apt update && apt install -y docker.io
CMD ["python", "remote.py"]
