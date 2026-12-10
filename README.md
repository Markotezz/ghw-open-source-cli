# GHW Open Source CLI

A zero-dependency Python command-line utility built during **MLH Global Hack Week: Open Source Week (December 2026)** for inspecting public GitHub repository metrics and generating cryptographic digests.

## Usage

```bash
# Inspect open-source repository stats
python3 main.py repo MLH/mlh-policies

# Generate a SHA-256 digest
python3 main.py hash "open-source-week"
# ghw-open-source-cli