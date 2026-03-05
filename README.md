# databridge

A lightweight Python utility for syncing structured data between local sources and remote endpoints.

## Overview

databridge handles incremental data sync with conflict resolution, retry logic, and structured logging. It is designed for pipelines where reliability and auditability matter.

## Features

- Incremental sync with delta detection
- Configurable retry and backoff
- Structured JSON logging
- Environment-based configuration
- Support for CSV, JSON, and database sources

## Requirements

- Python 3.9+
- pip

## Installation

```bash
git clone https://github.com/akrine2000/databridge.git
cd databridge
pip install -r requirements.txt
```

## Configuration

Copy the example environment file and fill in your values:

```bash
cp .env.example .env
```

Edit `.env` with your source and destination settings.

## Usage

```bash
python -m databridge.sync --config config/sync.yaml
```

## Project Structure

```
databridge/
├── src/
│   └── databridge/
│       ├── sync.py
│       ├── connectors.py
│       └── logger.py
├── config/
│   └── sync.yaml
├── docs/
│   └── setup.md
├── tests/
└── requirements.txt
```

## License

MIT
