FROM python:3.11-slim
WORKDIR /app
RUN pip install --no-cache-dir flask
COPY src ./src
EXPOSE 5000
CMD ["python", "-m", "src.app"]
