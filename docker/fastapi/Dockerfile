FROM python:3.11

WORKDIR /app
ENV PYTHONPATH=/app

COPY requirements.txt /app/requirements.txt

COPY app /app

RUN pip install --no-cache-dir -r /app/requirements.txt

CMD ["sh", "-c", "ls -l /app && uvicorn main:app --host 0.0.0.0 --port 8000 --reload"]

