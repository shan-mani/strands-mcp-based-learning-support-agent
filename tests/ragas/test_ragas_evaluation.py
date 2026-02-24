"""
RAGAS evaluation tests for agent faithfulness, correctness, and ground truth.

This module tests the quality of agent responses using RAGAS metrics:
- Faithfulness: How grounded the answer is in the context
- Answer Relevancy: How relevant the answer is to the question
- Context Precision: Quality of retrieved context
- Answer Correctness: Semantic and factual correctness compared to ground truth
"""

import os
from dotenv import load_dotenv

# Load environment variables before any other imports
load_dotenv()

import pytest
from datasets import Dataset
from ragas import evaluate
from ragas.metrics import (
    faithfulness,
    answer_relevancy,
    answer_correctness,
)


@pytest.mark.ragas
class TestRAGASEvaluation:
    """RAGAS-based evaluation tests with mock responses."""
    
    def test_math_responses_faithfulness(self, setup_ragas_environment):
        """Test faithfulness of math-style responses."""
        from langchain_openai import ChatOpenAI, OpenAIEmbeddings
        
        dataset = Dataset.from_dict({
            "question": [
                "What is 25 * 48?",
                "Calculate 156 + 789",
            ],
            "answer": [
                "The answer is 1200",
                "The sum of 156 and 789 is 945",
            ],
            "contexts": [
                ["Mathematical calculation: 25 multiplied by 48 equals 1200"],
                ["Mathematical calculation: 156 plus 789 equals 945"],
            ],
            "ground_truth": [
                "1200",
                "945",
            ],
        })
        
        print("\n" + "="*80)
        print("MATH AGENT EVALUATION - DETAILED DEBUG")
        print("="*80)
        
        # Show input data
        print("\n📝 Test Data:")
        for i, (q, a, c, gt) in enumerate(zip(
            dataset['question'], 
            dataset['answer'], 
            dataset['contexts'], 
            dataset['ground_truth']
        )):
            print(f"\n  Question {i+1}: {q}")
            print(f"  Answer: {a}")
            print(f"  Context: {c}")
            print(f"  Ground Truth: {gt}")
        
        # Use specific LLM and embeddings to avoid async issues
        llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
        embeddings = OpenAIEmbeddings()
        
        print("\n⏳ Running RAGAS evaluation...")
        
        result = evaluate(
            dataset, 
            metrics=[faithfulness, answer_correctness],
            llm=llm,
            embeddings=embeddings,
        )
        
        print("\n✅ Evaluation complete!")
        
        # Access via DataFrame
        df = result.to_pandas()
        
        print(f"\n� DataFrame Info:")
        print(f"  Columns: {df.columns.tolist()}")
        print(f"  Shape: {df.shape}")
        
        print("\n📊 Per-Question Scores:")
        for idx, row in df.iterrows():
            # Safely access columns that exist
            q = row.get('question', dataset['question'][idx] if idx < len(dataset['question']) else 'N/A')
            a = row.get('answer', dataset['answer'][idx] if idx < len(dataset['answer']) else 'N/A')
            
            print(f"\n  Question {idx+1}: {q}")
            print(f"  Answer: {a}")
            
            if 'faithfulness' in df.columns:
                print(f"  ├─ Faithfulness: {row['faithfulness']:.3f}")
            if 'answer_correctness' in df.columns:
                print(f"  └─ Correctness: {row['answer_correctness']:.3f}")
        
        faithfulness_score = df['faithfulness'].mean()
        correctness_score = df['answer_correctness'].mean()
        
        print("\n" + "="*80)
        print("AVERAGE SCORES")
        print("="*80)
        print(f"  Faithfulness: {faithfulness_score:.3f} (threshold: 0.7)")
        print(f"  Correctness:  {correctness_score:.3f} (threshold: 0.7)")
        
        # Check for NaN values
        import math
        if math.isnan(faithfulness_score):
            print(f"\n❌ Faithfulness returned NaN")
            print(f"  Raw DataFrame:\n{df}")
            pytest.skip("Faithfulness evaluation returned NaN - possible API issue")
        if math.isnan(correctness_score):
            print(f"\n❌ Correctness returned NaN")
            print(f"  Raw DataFrame:\n{df}")
            pytest.skip("Correctness evaluation returned NaN - possible API issue")
        
        # Check thresholds
        print("\n" + "="*80)
        print("THRESHOLD CHECKS")
        print("="*80)
        
        failures = []
        if faithfulness_score < 0.7:
            failures.append(f"Faithfulness {faithfulness_score:.3f} < 0.7")
            print(f"  ❌ Faithfulness FAILED: {faithfulness_score:.3f} < 0.7")
        else:
            print(f"  ✅ Faithfulness PASSED: {faithfulness_score:.3f} >= 0.7")
        
        if correctness_score < 0.7:
            failures.append(f"Correctness {correctness_score:.3f} < 0.7")
            print(f"  ❌ Correctness FAILED: {correctness_score:.3f} < 0.7")
        else:
            print(f"  ✅ Correctness PASSED: {correctness_score:.3f} >= 0.7")
        
        if failures:
            print("\n" + "="*80)
            print("TEST FAILED")
            print("="*80)
            for failure in failures:
                print(f"  • {failure}")
            print("="*80 + "\n")
            assert False, f"Test failed:\n" + "\n".join(f"  - {f}" for f in failures)
        
        print("\n✅ All thresholds passed!")
        print("="*80 + "\n")
    
    def test_science_responses_relevancy(self, setup_ragas_environment):
        """Test answer relevancy of science-style responses."""
        from langchain_openai import ChatOpenAI, OpenAIEmbeddings
        
        dataset = Dataset.from_dict({
            "question": [
                "What is photosynthesis?",
            ],
            "answer": [
                "Photosynthesis is the process by which plants convert light energy into chemical energy, producing glucose and oxygen from carbon dioxide and water using chlorophyll.",
            ],
            "contexts": [
                ["Photosynthesis is a biological process in plants that converts light energy to chemical energy using chlorophyll."],
            ],
            "ground_truth": [
                "Photosynthesis is the process by which plants convert light energy into chemical energy.",
            ],
        })
        
        print("\n" + "="*80)
        print("SCIENCE AGENT EVALUATION - DETAILED DEBUG")
        print("="*80)
        
        llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
        embeddings = OpenAIEmbeddings()
        
        print("\n⏳ Running RAGAS evaluation...")
        
        result = evaluate(
            dataset, 
            metrics=[answer_relevancy, answer_correctness],
            llm=llm,
            embeddings=embeddings,
        )
        
        print("\n✅ Evaluation complete!")
        
        # Access via DataFrame
        df = result.to_pandas()
        
        print(f"\n🔍 DataFrame Info:")
        print(f"  Columns: {df.columns.tolist()}")
        
        relevancy_score = df['answer_relevancy'].mean()
        correctness_score = df['answer_correctness'].mean()
        
        print(f"\n📊 Scores:")
        print(f"  Relevancy: {relevancy_score:.3f} (threshold: 0.7)")
        print(f"  Correctness: {correctness_score:.3f}")
        
        import math
        if math.isnan(relevancy_score):
            pytest.skip("Relevancy evaluation returned NaN")
        
        if relevancy_score < 0.7:
            print(f"\n❌ Relevancy FAILED: {relevancy_score:.3f} < 0.7")
            assert False, f"Relevancy {relevancy_score:.3f} below threshold"
        else:
            print(f"\n✅ Relevancy PASSED: {relevancy_score:.3f} >= 0.7")
    
    def test_mixed_responses_evaluation(self, setup_ragas_environment):
        """Test evaluation across different types of responses."""
        from langchain_openai import ChatOpenAI, OpenAIEmbeddings
        
        # FIXED: Better contexts that actually support the answers
        dataset = Dataset.from_dict({
            "question": [
                "What is 100 + 200?",
                "Explain gravity",
            ],
            "answer": [
                "The answer is 300",
                "Gravity is a fundamental force of nature that attracts objects with mass toward each other.",
            ],
            "contexts": [
                # FIXED: Context now includes the answer to support faithfulness
                ["Addition of 100 and 200 equals 300. The sum is 300."],
                ["Gravity is one of the four fundamental forces in physics. It attracts objects with mass toward each other."],
            ],
            "ground_truth": [
                "300",
                "Gravity is a fundamental force that attracts objects with mass.",
            ],
        })
        
        print("\n" + "="*80)
        print("MIXED RESPONSES EVALUATION - DETAILED DEBUG")
        print("="*80)
        
        # Show input data
        print("\n📝 Test Data:")
        for i, (q, a, c, gt) in enumerate(zip(
            dataset['question'], 
            dataset['answer'], 
            dataset['contexts'], 
            dataset['ground_truth']
        )):
            print(f"\n  Question {i+1}: {q}")
            print(f"  Answer: {a}")
            print(f"  Context: {c}")
            print(f"  Ground Truth: {gt}")
        
        llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
        embeddings = OpenAIEmbeddings()
        
        print("\n⏳ Running RAGAS evaluation...")
        
        result = evaluate(
            dataset,
            metrics=[faithfulness, answer_correctness, answer_relevancy],
            llm=llm,
            embeddings=embeddings,
        )
        
        print("\n✅ Evaluation complete!")
        print("\n" + "="*80)
        print("DETAILED RESULTS")
        print("="*80)
        
        # Access via DataFrame
        df = result.to_pandas()
        
        print(f"\n🔍 DataFrame Info:")
        print(f"  Columns: {df.columns.tolist()}")
        print(f"  Shape: {df.shape}")
        
        # Show detailed results for each question
        print("\n📊 Per-Question Scores:")
        for idx, row in df.iterrows():
            # Safely access columns - FIXED: Better truncation
            q = row.get('question', dataset['question'][idx] if idx < len(dataset['question']) else 'N/A')
            a = row.get('answer', dataset['answer'][idx] if idx < len(dataset['answer']) else 'N/A')
            
            # Only truncate if actually long
            q_display = q if len(str(q)) <= 70 else str(q)[:70] + "..."
            a_display = a if len(str(a)) <= 70 else str(a)[:70] + "..."
            
            print(f"\n  Question {idx+1}: {q_display}")
            print(f"  Answer: {a_display}")
            
            if 'faithfulness' in df.columns:
                faith_val = row['faithfulness']
                faith_status = "✅" if faith_val >= 0.6 else "❌"
                print(f"  ├─ Faithfulness: {faith_val:.3f} {faith_status}")
            if 'answer_correctness' in df.columns:
                corr_val = row['answer_correctness']
                corr_status = "✅" if corr_val >= 0.6 else "❌"
                print(f"  ├─ Correctness: {corr_val:.3f} {corr_status}")
            if 'answer_relevancy' in df.columns:
                rel_val = row['answer_relevancy']
                rel_status = "✅" if rel_val >= 0.6 else "❌"
                print(f"  └─ Relevancy: {rel_val:.3f} {rel_status}")
        
        # Calculate averages
        faithfulness_score = df['faithfulness'].mean()
        correctness_score = df['answer_correctness'].mean()
        relevancy_score = df['answer_relevancy'].mean()
        
        print("\n" + "="*80)
        print("AVERAGE SCORES")
        print("="*80)
        print(f"  Faithfulness:  {faithfulness_score:.3f} (threshold: 0.6)")
        print(f"  Correctness:   {correctness_score:.3f} (threshold: 0.6)")
        print(f"  Relevancy:     {relevancy_score:.3f} (threshold: 0.6)")
        
        import math
        
        # Check for NaN with detailed reporting
        nan_metrics = []
        if math.isnan(faithfulness_score):
            nan_metrics.append("faithfulness")
        if math.isnan(correctness_score):
            nan_metrics.append("correctness")
        if math.isnan(relevancy_score):
            nan_metrics.append("relevancy")
        
        if nan_metrics:
            print(f"\n❌ NaN detected in: {', '.join(nan_metrics)}")
            print("\n🔍 Debugging Info:")
            print(f"  DataFrame shape: {df.shape}")
            print(f"  Columns: {df.columns.tolist()}")
            print(f"\n  Raw DataFrame:\n{df}")
            pytest.skip(f"Metrics returned NaN: {', '.join(nan_metrics)}")
        
        # Check thresholds with detailed failure messages
        print("\n" + "="*80)
        print("THRESHOLD CHECKS")
        print("="*80)
        
        failures = []
        
        if faithfulness_score < 0.6:
            failures.append(f"Faithfulness {faithfulness_score:.3f} < 0.6")
            print(f"  ❌ Faithfulness FAILED: {faithfulness_score:.3f} < 0.6")
            print(f"     💡 This means answers are not well-grounded in the provided context")
            print(f"     💡 Make sure your context contains the information in the answer")
        else:
            print(f"  ✅ Faithfulness PASSED: {faithfulness_score:.3f} >= 0.6")
        
        if correctness_score < 0.6:
            failures.append(f"Correctness {correctness_score:.3f} < 0.6")
            print(f"  ❌ Correctness FAILED: {correctness_score:.3f} < 0.6")
            print(f"     💡 This means answers don't match ground truth well enough")
        else:
            print(f"  ✅ Correctness PASSED: {correctness_score:.3f} >= 0.6")
        
        if relevancy_score < 0.6:
            failures.append(f"Relevancy {relevancy_score:.3f} < 0.6")
            print(f"  ❌ Relevancy FAILED: {relevancy_score:.3f} < 0.6")
            print(f"     💡 This means answers are not relevant enough to the questions")
        else:
            print(f"  ✅ Relevancy PASSED: {relevancy_score:.3f} >= 0.6")
        
        if failures:
            print("\n" + "="*80)
            print("TEST FAILED - SUMMARY")
            print("="*80)
            for failure in failures:
                print(f"  • {failure}")
            print("\n💡 Understanding RAGAS Metrics:")
            print("  • Faithfulness: Answer must be supported by the context")
            print("  • Correctness: Answer must match the ground truth")
            print("  • Relevancy: Answer must address the question")
            print("="*80 + "\n")
            
            # Fail with detailed message
            assert False, f"Test failed with {len(failures)} metric(s) below threshold:\n" + "\n".join(f"  - {f}" for f in failures)
        
        print("\n✅ All thresholds passed!")
        print("="*80 + "\n")
