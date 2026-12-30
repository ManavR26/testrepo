FROM python:3.9-slim
WORKDIR /app
COPY . .
USER 0
CMD ["python", "app.py"]
