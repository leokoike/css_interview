FROM python:3.12-slim

# The installer requires curl (and certificates) to download the release archive
RUN apt-get update && apt-get install -y --no-install-recommends curl ca-certificates

# Download the latest installer
ADD https://astral.sh/uv/install.sh /uv-installer.sh

# Run the installer then remove it
RUN sh /uv-installer.sh && rm /uv-installer.sh

# Ensure the installed binary is on the `PATH`
ENV PATH="/root/.local/bin/:$PATH"

WORKDIR /app

RUN pip install -U pip

ENV PYTHONUNBUFFERED=1 \ 
    PYTHONPATH="/app"

COPY pyproject.toml uv.lock /app/

RUN uv sync --compile-bytecode

COPY src /app/src

EXPOSE 8000

CMD ["uv", "run", "gunicorn", "-c", "src/infra/api/gunicorn.conf.py", "--worker-class", "uvicorn.workers.UvicornWorker", "src.main:app"]