FROM oven/bun:1-alpine AS builder

WORKDIR /app
COPY frontend/ ./
RUN bun install
RUN bun run build

FROM nginx:alpine
COPY frontend/nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=builder /app/build /usr/share/nginx/html
EXPOSE 80
