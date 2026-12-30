# Flask Order API

A Flask service that manages products and orders. Its API is described by [specs/api_order_v3.yaml](specs/api_order_v3.yaml).

## Setup

Requires [Python 3.12](https://www.python.org/).

```shell
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows, activate the environment with `.venv\Scripts\activate.bat` or `.\.venv\Scripts\Activate.ps1`.

## Run

```shell
python app.py
```

The service listens on port 5000.

## Test

Tests use pytest and belong in the `test` directory.

```shell
pytest test
```

This needs Docker. It includes contract tests: [Specmatic](https://specmatic.io) checks the running service against the API specification, using [specmatic.yaml](specmatic.yaml) and the examples in `test/contract_examples`. The report is written to `build/reports/specmatic/test/html/index.html`.

## Lint the API specification

```shell
./scripts/lint-api-spec.sh
```

This also needs Docker. The report is written to `build/reports/specmatic/lint/openapi/html/index.html`. In CI, lint violations are reported but don't fail the build. Contract test failures do.

## Specmatic license

Without a license, Specmatic uses its trial license, which allows up to 200 tests per run. To use your own, put it in `~/.specmatic`, or set `SPECMATIC_LICENSE_CONTENT` (in CI, a repository secret with that name).
