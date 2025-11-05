FROM python:3.10-slim

# Instala dependências do sistema
RUN apt-get update && apt-get install -y \
    python3-opengl \
    mesa-utils \
    libglu1-mesa \
    libxext6 \
    libxrender1 \
    libsm6 \
    && rm -rf /var/lib/apt/lists/*

# Cria diretório da aplicação
WORKDIR /app

# Copia arquivos
COPY ./requirements.txt /home/python/
COPY ./python /home/python/code
RUN pip install --no-cache-dir -r /home/python/requirements.txt

