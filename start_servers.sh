#!/bin/bash

# Start all servers in the background
echo "Starting Server 1 on port 5001..."
uvicorn server1:app --reload --port 5001 &
SERVER1_PID=$!

echo "Starting Server 2 on port 5002..."
uvicorn server2:app --reload --port 5002 &
SERVER2_PID=$!

echo "Starting Server 3 on port 5003..."
uvicorn server3:app --reload --port 5003 &
SERVER3_PID=$!

echo "Starting Load Balancer on port 8000..."
uvicorn main:app --reload --port 8000 &
MAIN_PID=$!

echo ""
echo "All servers started!"
echo "Server 1 PID: $SERVER1_PID (port 5001)"
echo "Server 2 PID: $SERVER2_PID (port 5002)"
echo "Server 3 PID: $SERVER3_PID (port 5003)"
echo "Load Balancer PID: $MAIN_PID (port 8000)"
echo ""
echo "Press Ctrl+C to stop all servers"

# Wait for all background processes
wait

