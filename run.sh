#!/usr/bin/env bash
set -e

echo "Starting CUNY AI Innovation Platform..."

# Start Python AI service in background
echo "Starting AI service..."
cd ai-service
python -m uvicorn app:app --host 0.0.0.0 --port 8000 &
AI_PID=$!
cd ..

# Start Spring Boot
echo "Starting Spring Boot backend..."
./mvnw spring-boot:run &
SPRING_PID=$!

echo "AI Service PID: $AI_PID"
echo "Spring Boot PID: $SPRING_PID"
echo ""
echo "AI Service: http://localhost:8000"
echo "Backend:    http://localhost:8080"
echo ""
echo "Press Ctrl+C to stop both services."

wait
