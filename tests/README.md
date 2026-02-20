# Unit Tests

This directory contains unit tests for the Learning Support Agent project.

## Running Tests

### Run all tests:
```bash
pytest
```

### Run tests with coverage:
```bash
pytest --cov=. --cov-report=html
```

### Run specific test file:
```bash
pytest tests/test_helpers.py
```

### Run tests in verbose mode:
```bash
pytest -v
```

## Test Structure

- `test_helpers.py` - Tests for utility functions
- `test_math_tool.py` - Tests for math tool
- `test_science_tool.py` - Tests for science tool
- `test_search_tool.py` - Tests for search tool
- `test_agents.py` - Tests for agent creation functions
- `test_factory.py` - Tests for agent factory
- `test_config.py` - Tests for configuration

## Coverage

To generate a coverage report:
```bash
pytest --cov=. --cov-report=term-missing
```
