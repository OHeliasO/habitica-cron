# Habitica Cron

A small utility to run periodic tasks against the Habitica API. This repository contains the scripts and configuration used to schedule and execute Habitica cron.

## Features
- Run Habitica API cron endpoint
- Simple environment-driven configuration (User ID + API token)

## Prerequisites
- Python 3.11+
- Habitica account and API credentials

## Installation
1. Clone this repository:
   ```bash
   git clone <repo-url>
   cd habitica-cron
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   # or, if using conda:
   conda env create -f environment.yml
   conda activate HABITICA
   ```
3. Copy the sample environment file and fill in your Habitica credentials:
   ```bash
   cp .env-sample .env
   # Edit .env with your API User ID, API Token, Group ID, and Client Name
   ```

## Usage
Run the main script:
```bash
python src/main.py
```

