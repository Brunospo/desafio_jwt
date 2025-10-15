FROM python:3.11-alpine

WORKDIR /app_desafio

COPY . .

RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 3000

CMD ["python", "run.py"]