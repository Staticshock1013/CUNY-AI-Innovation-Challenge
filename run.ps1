# run.ps1 — Windows launcher

Write-Host "Starting CUNY AI Innovation Platform..."

# Start Python AI service
Write-Host "Starting AI service..."
Start-Process -NoNewWindow -FilePath "python" -ArgumentList "-m uvicorn app:app --host 0.0.0.0 --port 8000" -WorkingDirectory ".\ai-service"

# Start Spring Boot
Write-Host "Starting Spring Boot backend..."
Start-Process -NoNewWindow -FilePath ".\mvnw.cmd" -ArgumentList "spring-boot:run"

Write-Host ""
Write-Host "AI Service: http://localhost:8000"
Write-Host "Backend:    http://localhost:8080"
