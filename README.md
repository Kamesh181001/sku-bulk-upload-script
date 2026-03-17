# SKU Bulk Upload Script

Python script used to bulk insert SKUs and credit attributes using GraphQL APIs.

## Features

- Read SKU data from CSV
- Insert SKUs into database
- Add credit attributes to SKUs
- Disable large SKUs for regular flow
- Batch processing for large datasets

## Tech Stack

- Python
- GraphQL
- Requests
- CSV processing

## How It Works

1. Load SKU details from CSV file.
2. Insert SKUs using GraphQL mutation.
3. Insert SKU credit attributes.
4. Update large SKUs to disable regular flow.
5. Process SKUs in chunks.

## Run

```bash
python main.py