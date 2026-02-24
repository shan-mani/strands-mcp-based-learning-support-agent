#!/usr/bin/env python3
"""
Quick script to test RAGAS setup and run a simple evaluation.
"""

import os
from dotenv import load_dotenv

load_dotenv()

def check_environment():
    """Check if environment is properly configured."""
    print("🔍 Checking environment...")
    
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ OPENAI_API_KEY not found in environment")
        print("   Add it to your .env file")
        return False
    
    print("✓ OPENAI_API_KEY found")
    
    try:
        import ragas
        print(f"✓ RAGAS installed (version {ragas.__version__})")
    except ImportError:
        print("❌ RAGAS not installed")
        print("   Run: pip install -r requirements.txt")
        return False
    
    try:
        from datasets import Dataset
        print("✓ datasets library installed")
    except ImportError:
        print("❌ datasets not installed")
        return False
    
    return True


def run_simple_test():
    """Run a simple RAGAS evaluation test."""
    print("\n🧪 Running simple RAGAS test...\n")
    
    from datasets import Dataset
    from ragas import evaluate
    from ragas.metrics import answer_correctness, answer_relevancy
    
    # Simple test dataset
    test_data = {
        "question": ["What is 2 + 2?"],
        "answer": ["The answer is 4"],
        "ground_truth": ["4"],
        "contexts": [["Basic arithmetic addition"]],
    }
    
    dataset = Dataset.from_dict(test_data)
    
    print("Evaluating with RAGAS metrics...")
    result = evaluate(
        dataset,
        metrics=[answer_correctness, answer_relevancy],
    )
    
    print("\n✓ RAGAS Test Results:")
    print(f"  Answer Correctness: {result['answer_correctness']:.3f}")
    print(f"  Answer Relevancy: {result['answer_relevancy']:.3f}")
    print("\n✅ RAGAS is working correctly!")


if __name__ == "__main__":
    print("=" * 50)
    print("RAGAS Setup Test")
    print("=" * 50 + "\n")
    
    if check_environment():
        print("\n✅ Environment is ready!\n")
        try:
            run_simple_test()
        except Exception as e:
            print(f"\n❌ Error running test: {e}")
            print("\nTroubleshooting:")
            print("1. Check your OPENAI_API_KEY is valid")
            print("2. Ensure you have internet connection")
            print("3. Run: pip install -r requirements.txt")
    else:
        print("\n❌ Environment setup incomplete")
        print("\nNext steps:")
        print("1. Add OPENAI_API_KEY to .env file")
        print("2. Run: pip install -r requirements.txt")
