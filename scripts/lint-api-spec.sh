#!/usr/bin/env bash
# Lint the OpenAPI specification with Specmatic. Requires Docker.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."

# Create these first, so Docker doesn't create them as root on Linux.
mkdir -p build/reports/specmatic "$HOME/.specmatic"

docker run --rm -e SPECMATIC_LICENSE_CONTENT \
  -v "$HOME/.specmatic:/root/.specmatic:ro" \
  -v "$PWD:/usr/src/app" -w /usr/src/app \
  specmatic/enterprise lint specs/api_order_v3.yaml --config specmatic-linter.yaml
