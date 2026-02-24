# RAGAS Evaluation Tests

Quality evaluation tests using LLM-as-a-judge metrics.

## Characteristics

- **Slow**: Takes seconds to minutes (API calls)
- **Costs Money**: Uses OpenAI API
- **Requires API Key**: Must set OPENAI_API_KEY
- **Real Evaluation**: Tests actual output quality

## Setup

```bash
# Add to .env file
OPENAI_API_KEY=your-key-here

# Install dependencies
pip install -r requirements.txt
```

## Run

```bash
# All RAGAS tests
pytest tests/ragas/ -v

# Quick tests only (skip slow integration)
pytest tests/ragas/ -m "not slow" -v

# Specific test
pytest tests/ragas/test_ragas_evaluation.py::TestRAGASEvaluation::test_math_agent_faithfulness -v
```

## When to Run

- Before releases
- Nightly in CI/CD
- After major changes
- When evaluating model changes
- NOT on every commit (too slow/expensive)

## What They Test

- **Faithfulness**: Are answers grounded in context?
- **Correctness**: Do answers match ground truth?
- **Relevancy**: Are answers relevant to questions?
- **Context Precision**: Is retrieved context high quality?

## Cost Considerations

Each test makes multiple API calls. Estimate:
- Simple test: ~$0.01-0.05
- Full test suite: ~$0.50-2.00

Use `make test-ragas-quick` to skip expensive integration tests during development.
