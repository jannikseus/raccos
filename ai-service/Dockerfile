FROM python:3.14-slim

COPY --from=ghcr.io/astral-sh/uv:0.7.12 /uv /uvx /bin/

WORKDIR /app
ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy

COPY pyproject.toml ./
COPY ai-service ./ai-service
RUN uv sync --no-dev --package raccos-ai-service

ENV PATH="/app/.venv/bin:$PATH"
EXPOSE 8000
CMD ["uvicorn", "raccos_ai.main:app", "--host", "0.0.0.0", "--port", "8000"]
