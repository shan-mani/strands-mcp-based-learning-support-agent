.PHONY: test test-unit test-ragas test-all install help

help:  ## Show this help message
	@echo "Available commands:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'

install:  ## Install dependencies
	pip install -r requirements.txt

test-unit:  ## Run fast unit tests only (no API calls)
	@echo "Running unit tests..."
	pytest tests/unit/ -v

test-ragas:  ## Run RAGAS evaluation tests (requires API key)
	@echo "Running RAGAS tests..."
	@if [ -z "$$OPENAI_API_KEY" ]; then \
		echo "Error: OPENAI_API_KEY not set"; \
		exit 1; \
	fi
	pytest tests/ragas/ -v

test-ragas-quick:  ## Run RAGAS tests without slow integration tests
	@echo "Running quick RAGAS tests..."
	pytest tests/ragas/ -v -m "not slow"

test-all:  ## Run all tests (unit + RAGAS)
	@echo "Running all tests..."
	pytest tests/ -v

test:  ## Run unit tests (default, fast)
	@$(MAKE) test-unit

coverage:  ## Run tests with coverage report
	pytest tests/unit/ --cov=agents --cov=tools --cov=utils --cov-report=html --cov-report=term
	@echo "Coverage report generated in htmlcov/index.html"

coverage-all:  ## Run all tests with coverage
	pytest tests/ --cov=agents --cov=tools --cov=utils --cov-report=html --cov-report=term
