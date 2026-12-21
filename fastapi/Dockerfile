FROM python:3.12-slim

WORKDIR /app

RUN pip3 install "fastapi[standard]" pymongo

COPY fastapi/ .

EXPOSE 8000

CMD ["fastapi", "run", "main.py", "--port", "8000"]
