FROM python:3.12-slim

WORKDIR /app
RUN pip install --no-cache-dir uv==0.14.0

COPY pyproject.toml uv.lock ./
RUN uv sync --locked --dev --no-install-project

COPY README.md ./
COPY src/ ./src/
COPY tests/ ./tests/
RUN uv sync --locked --dev

CMD ["uv", "run", "--no-sync", "pytest", "-q"]
