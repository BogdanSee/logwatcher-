# 🔍 LogWatcher — Automated Log Analyzer & Alert System

A Python-based tool that automatically reads log files, detects anomalies and error spikes, generates HTML reports, and sends Slack alerts when thresholds are exceeded.

Built to automate what NOC/SRE engineers do manually — monitoring logs and detecting incidents before they escalate.

---

## 🚀 Features

- Parses log files and extracts structured events (timestamp, level, message)
- Detects error spikes within a configurable time window
- Generates HTML reports with color-coded events and statistics
- Sends Slack alerts via webhook when anomalies are detected
- Fully containerized with Docker

---

## 📁 Project Structure

logwatcher/
├── main.py # Entry point — runs the full pipeline
├── parser.py # Reads and parses log files using regex
├── analyzer.py # Detects spikes and anomalies
├── alerter.py # Sends Slack alerts via webhook
├── reporter.py # Generates HTML reports
├── config.yaml # Configuration file
├── sample_logs/ # Sample log files for testing
├── reports/ # Auto-generated HTML reports
├── Dockerfile # Container definition
└── docker-compose.yml

## ⚙️ Usage

### Run directly with Python

Bash


python3 main.py --log-file sample_logs/app.log --threshold 5 --window 5


### Run with Docker

Bash


docker build -t logwatcher .
docker run --rm \
  -v $(pwd)/sample_logs:/app/sample_logs \
  -v $(pwd)/reports:/app/reports \
  logwatcher


### With Slack alerts

Bash


python3 main.py \
  --log-file sample_logs/app.log \
  --threshold 5 \
  --window 5 \
  --slack-webhook https://hooks.slack.com/services/YOUR/WEBHOOK/URL


---

## 🛠 Arguments

| Argument | Description | Default |
|---|---|---|
| --log-file | Path to the log file | required |
| --threshold | Number of errors to trigger a spike | 5 |
| --window | Time window in minutes | 5 |
| --slack-webhook | Slack webhook URL | None |
| --report-dir | Directory for HTML reports | reports/ |

---

## 🧰 Tech Stack

- Python — core logic (re, argparse, datetime, collections)
- Docker — containerization
- requests — Slack webhook HTTP calls
- Bash + Cron — scheduled automation
- Git — version control
