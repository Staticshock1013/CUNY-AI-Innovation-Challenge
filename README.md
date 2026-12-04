# CUNY AI Innovation Challenge

An AI-powered platform for CUNY students to discover clubs, events, and campus resources.

## Overview

This project is a full-stack application combining a Java Spring Boot backend with a Python AI microservice to deliver personalized club and event recommendations for CUNY students.

## Tech Stack

- **Backend**: Java (Spring Boot)
- **AI Service**: Python (FastAPI)
- **Frontend**: Thymeleaf templates + static assets
- **CI/CD**: GitHub Actions

## Getting Started

### Prerequisites

- Java 17+
- Maven 3.8+
- Python 3.10+
- pip

### Run (Linux/macOS)

```bash
./run.sh
```

### Run (Windows)

```powershell
./run.ps1
```

## Project Structure

```
cuny-ai-innovation-challenge/
├── src/                  # Java Spring Boot application
├── ai-service/           # Python AI microservice
├── docs/                 # Project documentation
├── data/                 # Datasets and seed data
└── .github/workflows/    # CI pipeline
```

## Documentation

- [Product Requirements](docs/PRD.md)
- [Architecture](docs/ARCHITECTURE.md)
- [API Reference](docs/API.md)
- [Design System](docs/DESIGN_SYSTEM.md)
- [Demo Script](docs/DEMO_SCRIPT.md)

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

MIT
