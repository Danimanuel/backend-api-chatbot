# Usando Python 3.11 slim
FROM python:3.11-slim

# Diretório de trabalho
WORKDIR /app

# Copia dependências
COPY requirements.txt .

# Instala dependências
RUN pip install --no-cache-dir -r requirements.txt

# Copia o restante do código da API
COPY . .

# Expõe a porta que a API vai rodar
EXPOSE 8000

# Comando para rodar a API com Gunicorn
CMD ["gunicorn", "chatapi.wsgi:application", "--bind", "0.0.0.0:8000"]
