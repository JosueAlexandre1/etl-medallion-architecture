FROM python:3.12-slim

WORKDIR /app

RUN apt-get update && apt-get install -y gcc libpq-dev curl netcat-traditional && rm -rf /var/lib/apt/lists/*

RUN pip install --upgrade pip

# Copia os arquivos do projeto
COPY . .

# Instala dependências
RUN pip install --no-cache-dir psycopg2 pandas pyarrow

RUN rm -rf /root/.cache/pip

COPY wait-for-it.sh ./
RUN chmod +x wait-for-it.sh

CMD ["python", "populate_db.py"]