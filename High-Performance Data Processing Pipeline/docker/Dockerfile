FROM python:3.10

WORKDIR /app

COPY . .

RUN pip install fastapi uvicorn psutil sqlalchemy pytest

CMD ["python", "main.py"]