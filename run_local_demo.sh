#!/bin/bash

# TEACHING: This script automates the demo.
# 1. Starts the containers.
# 2. Waits for them to be ready.
# 3. Triggers a run via the API.

echo "Starting services..."
docker-compose up -d

echo "Waiting for services to be ready..."
sleep 10

echo "Triggering analysis for demo URLs..."
# We use curl to hit our own API.
curl -X POST "http://localhost:8000/run" \
     -H "Content-Type: application/json" \
     -d '{"urls": ["https://example.com", "https://www.python.org"]}'

echo ""
echo "Analysis triggered! Check the logs with: docker-compose logs -f app"
