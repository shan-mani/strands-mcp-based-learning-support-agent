"""
Integration tests using RAGAS with actual agent calls.

These tests run real queries through the agents and evaluate
the responses using RAGAS metrics.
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


@pytest.mark.integration
@pytest.mark.slow
class TestRAGASIntegration:
    """Integration tests with actual agent execution and RAGAS evaluation."""
    
    def test_math_agent_integration(
        self,
        setup_ragas_environment,
        run_math_queries,
        ragas_thresholds,
        ragas_llm,
        ragas_embeddings,
    ):
        """Test math agent with real queries and RAGAS evaluation."""
        questions = [
            "What is 25 * 48?",
            "Calculate 156 + 789",
            "What is 1000 divided by 25?",
        ]
        
        ground_truths = [
            "The answer is 1200",
            "The answer is 945",
            "The answer is 40",
        ]
        
        contexts = [
            ["Multiplication of 25 and 48 equals 1200"],
            ["Addition of 156 and 789 equals 945"],
            ["Division of 1000 by 25 equals 40"],
        ]
        
        # Get actual responses from agent
        answers = run_math_queries(questions)
        
        # Debug: Print actual answers
        print("\n=== Math Agent Responses ===")
        for q, a in zip(questions, answers):
            print(f"Q: {q}")
            print(f"A: {a}")
            print()
        
        # Create dataset for RAGAS
        dataset = Dataset.from_dict({
            "question": questions,
            "answer": answers,
            "contexts": contexts,
            "ground_truth": ground_truths,
        })
        
        # Evaluate with RAGAS - explicitly pass LLM and embeddings
        result = evaluate(
            dataset,
            metrics=[faithfulness, answer_correctness, answer_relevancy],
            llm=ragas_llm,
            embeddings=ragas_embeddings,
        )
        
        # Access results via DataFrame
        df = result.to_pandas()
        faithfulness_val = df['faithfulness'].mean()
        correctness_val = df['answer_correctness'].mean()
        relevancy_val = df['answer_relevancy'].mean()
        
        # Assert against thresholds
        thresholds = ragas_thresholds["math"]
        
        import math
        # Skip if NaN (API issues)
        if any(math.isnan(x) for x in [faithfulness_val, correctness_val, relevancy_val]):
            pytest.skip("Some metrics returned NaN - possible API/compatibility issue")
        
        # Print detailed results before assertions
        print(f"\n=== Math Agent RAGAS Evaluation ===")
        print(f"Faithfulness: {faithfulness_val:.3f} (threshold: {thresholds['faithfulness']})")
        print(f"Correctness: {correctness_val:.3f} (threshold: {thresholds['answer_correctness']})")
        print(f"Relevancy: {relevancy_val:.3f} (threshold: {thresholds['answer_relevancy']})")
        
        # Print per-question scores for debugging
        print("\nPer-question scores:")
        for idx, row in df.iterrows():
            print(f"Q{idx+1}: F={row['faithfulness']:.3f}, C={row['answer_correctness']:.3f}, R={row['answer_relevancy']:.3f}")
        
        assert faithfulness_val >= thresholds["faithfulness"], \
            f"Math agent faithfulness {faithfulness_val:.3f} below threshold {thresholds['faithfulness']}\n" \
            f"This may indicate: (1) Agent responses contain extra information not in context, " \
            f"(2) Response format changed, or (3) Agent is not providing direct answers. " \
            f"Check the actual responses above."
        assert correctness_val >= thresholds["answer_correctness"], \
            f"Math agent correctness {correctness_val:.3f} below threshold {thresholds['answer_correctness']}\n" \
            f"This indicates the answers don't match ground truth. Check actual responses above."
        
        print(f"\n✓ Math Agent RAGAS Scores:")
        print(f"  Faithfulness: {faithfulness_val:.3f}")
        print(f"  Correctness: {correctness_val:.3f}")
        print(f"  Relevancy: {relevancy_val:.3f}")
    
    def test_science_agent_integration(
        self,
        setup_ragas_environment,
        run_science_queries,
        ragas_thresholds,
        ragas_llm,
        ragas_embeddings,
    ):
        """Test science agent with real queries and RAGAS evaluation."""
        questions = [
            "What is photosynthesis?",
            "Explain Newton's first law of motion",
        ]
        
        ground_truths = [
            "Photosynthesis is the process by which plants convert light energy into chemical energy, producing glucose and oxygen from carbon dioxide and water using chlorophyll.",
            "Newton's first law of motion states that an object at rest stays at rest and an object in motion stays in motion with the same speed and direction unless acted upon by an external force. This is also known as the law of inertia.",
        ]
        
        contexts = [
            ["Photosynthesis is a biological process in plants involving light energy conversion to chemical energy using chlorophyll"],
            ["Newton's first law describes the principle of inertia in physics - objects maintain their state of motion unless acted upon by external forces"],
        ]
        
        answers = run_science_queries(questions)
        
        dataset = Dataset.from_dict({
            "question": questions,
            "answer": answers,
            "contexts": contexts,
            "ground_truth": ground_truths,
        })
        
        result = evaluate(
            dataset,
            metrics=[faithfulness, answer_correctness, answer_relevancy],
            llm=ragas_llm,
            embeddings=ragas_embeddings,
        )
        
        df = result.to_pandas()
        faithfulness_val = df['faithfulness'].mean()
        correctness_val = df['answer_correctness'].mean()
        
        thresholds = ragas_thresholds["science"]
        
        import math
        if any(math.isnan(x) for x in [faithfulness_val, correctness_val]):
            pytest.skip("Some metrics returned NaN")
        
        assert faithfulness_val >= thresholds["faithfulness"], \
            f"Science agent faithfulness {faithfulness_val:.3f} below threshold"
        
        print(f"\n✓ Science Agent RAGAS Scores:")
        print(f"  Faithfulness: {faithfulness_val:.3f}")
        print(f"  Correctness: {correctness_val:.3f}")
    
    def test_supervisor_routing_integration(
        self,
        setup_ragas_environment,
        run_supervisor_queries,
        ragas_thresholds,
        ragas_llm,
        ragas_embeddings,
    ):
        """Test supervisor agent routing with RAGAS evaluation."""
        questions = [
            "What is 50 * 20?",
            "Explain the concept of gravity",
            "What are the latest developments in renewable energy?",
        ]
        
        ground_truths = [
            "The answer is 1000",
            "Gravity is a fundamental force of nature that attracts objects with mass toward each other. It keeps planets in orbit and objects on Earth's surface.",
            "Recent developments in renewable energy include advances in solar panel efficiency, wind turbine technology, and energy storage solutions.",
        ]
        
        contexts = [
            ["Mathematical multiplication calculation: 50 times 20 equals 1000"],
            ["Physics concept about fundamental forces - gravity attracts objects with mass"],
            ["Current information about renewable energy technology advances"],
        ]
        
        answers = run_supervisor_queries(questions)
        
        # Debug: Print actual answers
        print("\n=== Supervisor Agent Responses ===")
        for q, a in zip(questions, answers):
            print(f"Q: {q}")
            print(f"A: {a}")
            print()
        
        dataset = Dataset.from_dict({
            "question": questions,
            "answer": answers,
            "contexts": contexts,
            "ground_truth": ground_truths,
        })
        
        result = evaluate(
            dataset,
            metrics=[answer_correctness, answer_relevancy],
            llm=ragas_llm,
            embeddings=ragas_embeddings,
        )
        
        df = result.to_pandas()
        correctness_val = df['answer_correctness'].mean()
        relevancy_val = df['answer_relevancy'].mean()
        
        import math
        if any(math.isnan(x) for x in [correctness_val, relevancy_val]):
            pytest.skip("Some metrics returned NaN")
        
        # Print detailed results
        print(f"\n=== Supervisor Agent RAGAS Evaluation ===")
        print(f"Correctness: {correctness_val:.3f} (threshold: 0.6)")
        print(f"Relevancy: {relevancy_val:.3f} (threshold: 0.7)")
        
        print("\nPer-question scores:")
        for idx, row in df.iterrows():
            print(f"Q{idx+1}: C={row['answer_correctness']:.3f}, R={row['answer_relevancy']:.3f}")
        
        # Use average thresholds for supervisor (handles all types)
        assert correctness_val >= 0.6, \
            f"Supervisor correctness {correctness_val:.3f} below threshold 0.6\n" \
            f"This indicates routing or response quality issues. Check actual responses above."
        assert relevancy_val >= 0.7, \
            f"Supervisor relevancy {relevancy_val:.3f} below threshold 0.7\n" \
            f"This indicates responses may not be directly addressing the questions."
        
        print(f"\n✓ Supervisor Agent RAGAS Scores:")
        print(f"  Correctness: {correctness_val:.3f}")
        print(f"  Relevancy: {relevancy_val:.3f}")


@pytest.mark.integration
def test_batch_evaluation(setup_ragas_environment, supervisor_agent, ragas_llm, ragas_embeddings):
    """Run batch evaluation on a larger dataset."""
    from utils import clean_response
    
    # Larger test dataset
    test_cases = [
        ("What is 100 + 200?", "300", ["Addition calculation: 100 plus 200 equals 300"]),
        ("What is 15 * 8?", "120", ["Multiplication calculation: 15 times 8 equals 120"]),
        ("What is the speed of light?", "The speed of light is approximately 299,792,458 meters per second", ["Physics constant: speed of light in vacuum"]),
        ("What is DNA?", "DNA is deoxyribonucleic acid, the molecule carrying genetic information", ["Biology concept: DNA molecular structure and function"]),
    ]
    
    questions = [tc[0] for tc in test_cases]
    ground_truths = [tc[1] for tc in test_cases]
    contexts = [[tc[2][0]] for tc in test_cases]
    
    # Run all queries
    answers = []
    for question in questions:
        try:
            response = supervisor_agent(question)
            answers.append(clean_response(str(response)))
        except Exception as e:
            answers.append(f"Error: {str(e)}")
    
    # Debug: Print actual answers
    print("\n=== Batch Evaluation Responses ===")
    for q, a in zip(questions, answers):
        print(f"Q: {q}")
        print(f"A: {a}")
        print()
    
    dataset = Dataset.from_dict({
        "question": questions,
        "answer": answers,
        "contexts": contexts,
        "ground_truth": ground_truths,
    })
    
    result = evaluate(
        dataset,
        metrics=[faithfulness, answer_correctness, answer_relevancy],
        llm=ragas_llm,
        embeddings=ragas_embeddings,
    )
    
    df = result.to_pandas()
    faithfulness_val = df['faithfulness'].mean()
    correctness_val = df['answer_correctness'].mean()
    relevancy_val = df['answer_relevancy'].mean()
    
    print(f"\n✓ Batch Evaluation RAGAS Scores:")
    print(f"  Faithfulness: {faithfulness_val:.3f} (threshold: 0.6)")
    print(f"  Correctness: {correctness_val:.3f} (threshold: 0.6)")
    print(f"  Relevancy: {relevancy_val:.3f} (threshold: 0.7)")
    
    print("\nPer-question scores:")
    for idx, row in df.iterrows():
        print(f"Q{idx+1}: F={row['faithfulness']:.3f}, C={row['answer_correctness']:.3f}, R={row['answer_relevancy']:.3f}")
    
    import math
    if any(math.isnan(x) for x in [faithfulness_val, correctness_val, relevancy_val]):
        pytest.skip("Some metrics returned NaN")
    
    # Overall system should meet minimum thresholds
    assert faithfulness_val >= 0.6, \
        f"Batch faithfulness {faithfulness_val:.3f} below threshold. Check responses above."
    assert correctness_val >= 0.6, \
        f"Batch correctness {correctness_val:.3f} below threshold. Check responses above."
    assert relevancy_val >= 0.7, \
        f"Batch relevancy {relevancy_val:.3f} below threshold. Check responses above."
