# Dependency Management

This project uses two requirements files for different use cases:

## Files

### `requirements.txt`
**Use for:** Development and flexible installations

Contains version ranges that allow compatible updates:
```bash
pip install -r requirements.txt
```

Pros:
- Gets bug fixes and security patches automatically
- More flexible for development
- Compatible with other projects

Cons:
- May introduce breaking changes
- Less reproducible across environments

### `requirements-lock.txt`
**Use for:** Production and reproducible builds

Contains exact pinned versions tested together:
```bash
pip install -r requirements-lock.txt
```

Pros:
- Guaranteed reproducibility
- Tested combination of versions
- Stable for CI/CD pipelines

Cons:
- Misses security updates
- Needs manual updates

## Recommended Usage

### Development
```bash
# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install with flexible versions
pip install -r requirements.txt
```

### Production / CI/CD
```bash
# Create virtual environment
python -m venv .venv
source .venv/bin/activate

# Install with locked versions
pip install -r requirements-lock.txt
```

### Testing RAGAS Integration
```bash
# Ensure you have the locked versions for consistent test results
pip install -r requirements-lock.txt

# Run RAGAS tests
pytest tests/ragas/ -v
```

## Updating Dependencies

### Update to latest compatible versions
```bash
pip install -r requirements.txt --upgrade
pip freeze > requirements-lock.txt
```

### Test after updating
```bash
# Run all tests to ensure compatibility
pytest tests/ -v

# Run RAGAS tests specifically
pytest tests/ragas/ -v
```

## Version Constraints Explained

- `>=X.Y.Z,<X+1.0.0` - Allow minor and patch updates, block major updates
- `>=X.Y.Z,<Y+1.0.0` - Allow patch updates only
- `==X.Y.Z` - Exact version (in lock file)

## Known Compatible Versions

The following versions are tested and known to work together:

- Python: 3.9+
- RAGAS: 0.1.21
- LangChain: 0.2.16
- OpenAI: 1.51.0
- Datasets: 2.19.0

## Troubleshooting

### Async/Sync Errors with RAGAS
If you see `Cannot use aembed_text() with a synchronous client`:
- Ensure `nest-asyncio>=1.5.0` is installed
- Use the locked versions: `pip install -r requirements-lock.txt`

### Import Errors
If you see `ModuleNotFoundError`:
- Activate your virtual environment
- Reinstall: `pip install -r requirements.txt`
- Verify: `pip list | grep ragas`

### Version Conflicts
If pip reports conflicts:
- Use the lock file: `pip install -r requirements-lock.txt`
- Or create fresh venv and reinstall
