#!/usr/bin/env python3
"""Debug script to test RAGAS evaluation."""

import os
from dotenv import load_dotenv
load_dotenv()

print("="*60)
print("RAGAS Debug Test")
print("="*60)

# Check imports
try:
    import ragas
    print(f"✓ RAGAS version: {ragas.__version__}")
except Exception as e:
    print(f"✗ RAGAS import error: {e}")
    exit(1)

try:
    from datasets import Dataset
    print("✓ datasets imported")
except Exception as e:
    print(f"✗ datasets import error: {e}")
    exit(1)

try:
    from ragas import evaluate
    from ragas.metrics import faithfulness, answer_correctness
    print("✓ RAGAS metrics imported")
except Exception as e:
    print(f"✗ RAGAS metrics import error: {e}")
    exit(1)

# Check API key
api_key = os.getenv("OPENAI_API_KEY")
if api_key:
    print(f"✓ API key found: {api_key[:10]}...")
else:
    print("✗ No API key found")
    exit(1)

# Create simple test dataset
print("\n" + "="*60)
print("Creating test dataset...")
print("="*60)

dataset = Dataset.from_dict({
    "question": ["What is 2 + 2?"],
    "answer": ["The answer is 4"],
    "contexts": [["Basic arithmetic: 2 plus 2 equals 4"]],
    "ground_truth": ["4"],
})

print(f"Dataset created with {len(dataset)} rows")
print(f"Columns: {dataset.column_names}")

# Run evaluation
print("\n" + "="*60)
print("Running RAGAS evaluation...")
print("="*60)

try:
    result = evaluate(
        dataset,
        metrics=[answer_correctness],
    )
    
    print(f"\n✓ Evaluation completed!")
    print(f"Result type: {type(result)}")
    print(f"Result: {result}")
    
    if hasattr(result, 'keys'):
        print(f"Keys: {list(result.keys())}")
        for key in result.keys():
            print(f"  {key}: {result[key]} (type: {type(result[key])})")
    
    # Try to access the score
    score = result.get('answer_correctness', 'NOT FOUND')
    print(f"\nAnswer correctness score: {score}")
    
    import math
    if isinstance(score, (int, float)):
        if math.isnan(score):
            print("⚠️  Score is NaN - this indicates an evaluation error")
        else:
            print(f"✓ Valid score: {score}")
    
except Exception as e:
    print(f"\n✗ Evaluation failed: {e}")
    import traceback
    traceback.print_exc()
    exit(1)

print("\n" + "="*60)
print("Debug test completed!")
print("="*60)
