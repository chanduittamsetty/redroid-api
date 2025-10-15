#!/bin/bash

echo "Starting Redroid..."

# Start Redroid in background
/system/bin/init &

# Wait for system to initialize
echo "Waiting for Android system to boot..."
sleep 15

# Start ADB server
echo "Starting ADB server..."
adb start-server
sleep 2

# Connect to local Redroid instance
echo "Connecting to Redroid..."
adb connect 127.0.0.1:5555
sleep 3

# Enable root access
echo "Enabling root access..."
adb -s 127.0.0.1:5555 root
sleep 2
adb connect 127.0.0.1:5555
sleep 2

# Verify connection
echo "Verifying ADB connection..."
adb devices

echo "Starting API server..."
cd /app
python3 api.py

