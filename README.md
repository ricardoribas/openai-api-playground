# open-api-project

Small Python examples using the OpenAI Python SDK.

## Files

- **`01_introduce_openai.py`**: Creates an `OpenAI()` client and calls `client.responses.create(...)` with a simple string prompt, then prints `response.output_text`.
- **`02_openai_response.py`**: Same client + `responses.create(...)`, but sends a small multi-turn **conversation list** as the `input`, then prints `response.output_text`.
- **`03_openai_websearch.py`**: Currently a minimal stub that imports `OpenAI` and instantiates `OpenAI()`.
- **`tests/`**: Pytest unit tests that **mock `openai.OpenAI`** so no real API calls are made.
- **`requirements.txt`**: Python dependencies (`openai`, `pytest`).

## Prerequisites

- `python3` and `pip3` installed
- An OpenAI API key available as an environment variable (commonly `OPENAI_API_KEY`)

## Setup (virtual environment)

From the project root:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip3 install -r requirements.txt
```

## Configure your API key

Set your API key in your shell (example for macOS/Linux):

```bash
export OPENAI_API_KEY="YOUR_KEY_HERE"
```

## Run the examples

With the venv activated:

```bash
python3 01_introduce_openai.py
python3 02_openai_response.py
python3 03_openai_websearch.py

# Other files can be executed. Each file contains a different feature supported by OpenAI
```

## Run unit tests

With the venv activated:

```bash
pytest
```

