FROM python:3.12-slim

RUN pip install fastapi[standard] pymongo

COPY fastapi/ fastapi/

EXPOSE 8000

CMD ["fastapi", "run", "fastapi/main.py"]