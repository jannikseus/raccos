FROM rust:1.85-bookworm AS builder

WORKDIR /app
COPY Cargo.toml rustfmt.toml ./
COPY backend ./backend
RUN cargo build --release --package raccos-backend

FROM debian:bookworm-slim
RUN apt-get update \
    && apt-get install --no-install-recommends -y ca-certificates \
    && rm -rf /var/lib/apt/lists/*
COPY --from=builder /app/target/release/raccos-backend /usr/local/bin/raccos-backend
EXPOSE 8001
CMD ["raccos-backend"]
