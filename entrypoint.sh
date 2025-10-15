#!/bin/bash

REDROID_HOST=${REDROID_HOST:-localhost}
REDROID_PORT=${REDROID_PORT:-5555}

echo "Starting API server..."
echo "Will connect to Redroid at: ${REDROID_HOST}:${REDROID_PORT}"

# Start ADB server
adb start-server
sleep 2

# Try to connect to Redroid (will retry in API if needed)
echo "Attempting to connect to Redroid..."
adb connect ${REDROID_HOST}:${REDROID_PORT}

# Start API
python3 api.py

