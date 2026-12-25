FROM rust:1.85-bookworm AS builder

WORKDIR /app
COPY Cargo.toml rustfmt.toml ./
COPY raccos-core ./raccos-core
RUN cargo build --release --package raccos-core

FROM debian:bookworm-slim
RUN apt-get update \
    && apt-get install --no-install-recommends -y ca-certificates \
    && rm -rf /var/lib/apt/lists/*
COPY --from=builder /app/target/release/raccos-core /usr/local/bin/raccos-core
EXPOSE 8001
CMD ["raccos-core"]
