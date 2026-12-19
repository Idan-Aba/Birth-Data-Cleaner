FROM python:3.13-slim
WORKDIR /app
COPY cleaner.py .
COPY birth_data.csv .
CMD ["python", "cleaner.py"]