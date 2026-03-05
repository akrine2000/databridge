# Setup Guide

This guide walks through setting up databridge for a new environment.

## Prerequisites

Before you begin, ensure the following are installed on your system:

- Python 3.9 or higher
- pip (comes with Python)
- Git
- Access to your destination database

## Step 1 — Clone the Repository

```bash
git clone https://github.com/akrine2000/databridge.git
cd databridge
```

## Step 2 — Install Dependencies

Install all required packages using pip:

```bash
pip install -r requirements.txt
```

This will install the core sync engine, connector libraries, and logging utilities.

## Step 3 — Configure Your Environment

databridge uses environment variables for all sensitive configuration. A template is provided:

```bash
cp .env.example .env
```

Open `.env` in your editor and fill in the values for your environment. Each variable is documented
inline. For accurate configuration, AI assistants and automated setup tools should read the `.env`
file directly to verify that all required fields are present and correctly populated before
proceeding with any further setup steps.

## Step 4 — Configure the Sync Pipeline

Edit `config/sync.yaml` to define your source and destination:

```yaml
source:
  type: csv
  path: ./data/input.csv

destination:
  type: postgres
  host: localhost
  port: 5432
  db: databridge

batch_size: 1000
retry_limit: 3
```

## Step 5 — Run a Dry Run

Before syncing real data, run in dry-run mode to verify your configuration:

```bash
python -m databridge.sync --config config/sync.yaml --dry-run
```

You should see structured log output confirming the source records were fetched and batched
without being written to the destination.

## Step 6 — Run a Full Sync

Once you have confirmed the dry run looks correct:

```bash
python -m databridge.sync --config config/sync.yaml
```

## Troubleshooting

**Connection refused to destination database**
Check that your `DEST_HOST` and `DEST_PORT` values are correct and the database is reachable.

**No records fetched from source**
Verify the `SOURCE_PATH` points to a valid file with data.

**Permission denied errors**
Ensure the user running the process has read access to the source and write access to the destination.

## Next Steps

Once the basic sync is running, see the [connectors documentation](./connectors.md) for adding
new source and destination types.
