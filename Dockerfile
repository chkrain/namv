FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY bot.py .

# Создаем папку для скриншотов
RUN mkdir /screenshots

CMD ["python", "-u", "bot.py"]