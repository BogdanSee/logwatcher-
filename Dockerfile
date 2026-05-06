# Use official Python image as base
FROM python:3.11-slim

# Set working directory inside container
WORKDIR /app

# Copy all project files into container
COPY . .

# Install required Python libraries
RUN pip install requests

# Default command to run the tool
CMD ["python3", "main.py", "--log-file", "sample_logs/app.log", "--threshold", "5", "--window", "5"]
