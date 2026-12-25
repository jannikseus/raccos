FROM oven/bun:1-alpine AS builder

WORKDIR /app
COPY raccos-ui/ ./
RUN bun install --frozen-lockfile
RUN bun run check
RUN bun run build

FROM nginx:alpine
COPY raccos-ui/nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=builder /app/dist /usr/share/nginx/html
EXPOSE 80
