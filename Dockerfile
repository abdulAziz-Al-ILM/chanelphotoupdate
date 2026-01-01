FROM python:3.10-slim

# Ishchi papkani belgilash
WORKDIR /app

# Fayllarni ko'chirish
COPY . .

# Kutubxonalarni o'rnatish
RUN pip install --no-cache-dir -r requirements.txt

# Botni ishga tushirish
CMD ["python", "main.py"]
