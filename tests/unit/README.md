# Unit Tests

Fast, isolated tests with no external dependencies.

## Characteristics

- **Fast**: Run in milliseconds
- **Free**: No API calls
- **Reliable**: No network dependencies
- **Isolated**: Use mocks and fixtures

## Run

```bash
# All unit tests
pytest tests/unit/ -v

# Specific test file
pytest tests/unit/test_agents.py -v

# With coverage
pytest tests/unit/ --cov=agents --cov=tools --cov-report=html
```

## When to Run

- On every code change
- Before committing
- In CI/CD on every push
- During development

## What They Test

- Function logic and behavior
- Error handling
- Edge cases
- Integration between components (mocked)
