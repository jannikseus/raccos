# Contracts

This directory contains shared API contracts generated or consumed by RaccOS services.

- Add the public REST contract in `openapi.yaml` once the Rust core exposes its API.
- Generate TypeScript types for `raccos-ui` and Python types for `raccos-ai` from that contract.
- Keep Rust-owned tool schemas in the Rust core; do not duplicate them in this directory.
