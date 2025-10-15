FROM redroid/redroid:12.0.0_64only-latest

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    python3-venv \
    adb \
    curl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip3 install --no-cache-dir -r requirements.txt

COPY api.py .
COPY session_generator.py .
COPY startup.sh .

RUN chmod +x startup.sh

EXPOSE 5555 8000

CMD ["/app/startup.sh"]

