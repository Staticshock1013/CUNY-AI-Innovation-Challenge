# Contributing

Thanks for contributing to the CUNY AI Innovation Challenge project!

## Workflow

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Commit your changes: `git commit -m "feat: describe your change"`
4. Push the branch: `git push origin feature/your-feature-name`
5. Open a Pull Request against `main`

## Commit Message Format

Use [Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` — new feature
- `fix:` — bug fix
- `docs:` — documentation only
- `chore:` — build/tooling changes
- `test:` — adding or updating tests

## Code Standards

- **Java**: Follow Google Java Style Guide
- **Python**: Follow PEP 8; use `black` for formatting

## Running Tests

```bash
# Java tests
./mvnw test

# Python tests
cd ai-service && pytest
```

## Pull Request Checklist

- [ ] Tests pass locally
- [ ] Code follows style guidelines
- [ ] Documentation updated if needed
- [ ] PR description explains the change
