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
