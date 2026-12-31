FROM node:26.15-slim AS ui
WORKDIR /ui
COPY lab/package*.json ./
RUN npm ci
COPY lab/app.tsx ./
RUN npm run build

FROM python:3.15.3-slim
COPY --from=ghcr.io/astral-sh/uv:0.13.9 /uv /usr/local/bin/uv
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --only-group lab
COPY lab/service.py lab/outcomes.py lab/assistant.py lab/events.csv lab/index.html ./lab/
COPY --from=ui /ui/dist ./lab/dist
USER 10001
CMD ["/app/.venv/bin/uvicorn","lab.service:app","--host","0.0.0.0"]
