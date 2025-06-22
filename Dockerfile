# Use a Python image with uv pre-installed
FROM ghcr.io/astral-sh/uv:python3.11-alpine

WORKDIR /app

# Enable bytecode compilation
ENV UV_COMPILE_BYTECODE=1

# Copy from the cache instead of linking since it's a mounted volume
ENV UV_LINK_MODE=copy

# Install the project's dependencies using the lockfile and settings
RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,source=uv.lock,target=uv.lock \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    uv sync --no-install-project --no-dev --frozen

ADD ./api /app/api
ADD ./core /app/core
ADD ./.python-version /app/.python-version
ADD ./pyproject.toml /app/pyproject.toml
ADD ./uv.lock /app/uv.lock

RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --no-dev --frozen

ENTRYPOINT []

EXPOSE 3000

CMD ["uv", "run", "api/api.py"]
