#!/bin/bash
# DSE Cloud & NPTEL Virtualization Setup Orchestration script
echo "=== Starting DSE Academic Virtualized Cluster Setup ==="

# Check if Docker is installed
if ! [ -x "$(command -v docker)" ]; then
  echo "Error: Docker engine is not installed on the virtual host. Please install Docker first."
  exit 1
fi

echo "Pulling micro-service containers..."
docker pull python:3.9-slim

echo "Deploying local sandbox instance..."
# Run active python DSE container
docker run -d --name dse-predictive-sandbox -v "$(pwd):/app" -w /app python:3.9-slim tail -f /dev/null

echo "DSE virtualization clusters launched successfully."
docker ps | grep dse-predictive-sandbox
