# syntax=docker/dockerfile:1

FROM python:3.13-slim AS base
WORKDIR /app

# Builder stage: install dependencies in a venv
FROM base AS builder
WORKDIR /app

# Copy only requirements file first for better caching
COPY --link requirments.txt ./

# Create virtual environment and install dependencies
RUN --mount=type=cache,target=/root/.cache/pip \
    python -m venv .venv && \
    .venv/bin/pip install --upgrade pip && \
    .venv/bin/pip install -r requirments.txt

# Copy application code and resources
COPY --link config/ ./config/
COPY --link configs/ ./configs/
COPY --link res/ ./res/
COPY --link run.py ./
COPY --link run.sh ./
COPY --link shoplifting_detection.py ./

# Final stage: create non-root user and set up runtime
FROM base AS final
WORKDIR /app

# Create a non-root user
RUN useradd -m appuser
USER appuser

# Copy venv and app files from builder
COPY --from=builder /app/.venv /app/.venv
COPY --from=builder /app/config /app/config
COPY --from=builder /app/configs /app/configs
COPY --from=builder /app/res /app/res
COPY --from=builder /app/run.py /app/run.py
COPY --from=builder /app/run.sh /app/run.sh
COPY --from=builder /app/shoplifting_detection.py /app/shoplifting_detection.py

ENV PATH="/app/.venv/bin:$PATH"

# Default command (can be overridden)
CMD ["python", "run.py"]
