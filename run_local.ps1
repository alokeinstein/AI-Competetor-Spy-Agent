# Check if Python is installed
$pythonVersion = python --version
if ($LASTEXITCODE -ne 0) {
    Write-Host "Python is not found in your PATH. Please install Python 3.11+." -ForegroundColor Red
    exit 1
}

Write-Host "Found $pythonVersion" -ForegroundColor Green

# Install dependencies
Write-Host "Installing Python dependencies..." -ForegroundColor Cyan
pip install -r requirements.txt

# Install Playwright browsers
Write-Host "Installing Playwright browsers..." -ForegroundColor Cyan
playwright install chromium

# Start the application
Write-Host "Starting AI Competitor Spy Agent..." -ForegroundColor Green
Write-Host "The API will be available at http://localhost:8000" -ForegroundColor Green
Write-Host "You can trigger a run by sending a POST request to /run" -ForegroundColor Green

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
