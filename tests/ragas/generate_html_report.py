#!/usr/bin/env python3
"""
Generate a beautiful HTML report from RAGAS evaluation results.
"""

import os
import sys
from datetime import datetime
from pathlib import Path
import pandas as pd

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from dotenv import load_dotenv
load_dotenv()

from datasets import Dataset
from ragas import evaluate
from ragas.metrics import (
    faithfulness,
    answer_relevancy,
    answer_correctness,
)


def generate_html_report(results_data, output_file="test-reports/ragas-report.html"):
    """Generate an HTML report from RAGAS evaluation results."""
    
    # Create output directory
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    
    # Calculate overall statistics
    all_scores = []
    for result in results_data:
        df = result['dataframe']
        all_scores.extend([
            df['faithfulness'].mean() if 'faithfulness' in df.columns else None,
            df['answer_correctness'].mean() if 'answer_correctness' in df.columns else None,
            df['answer_relevancy'].mean() if 'answer_relevancy' in df.columns else None,
        ])
    all_scores = [s for s in all_scores if s is not None and not pd.isna(s)]
    overall_avg = sum(all_scores) / len(all_scores) if all_scores else 0
    
    html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>RAGAS Evaluation Report</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
            min-height: 100vh;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 16px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            overflow: hidden;
        }}
        
        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 40px;
            text-align: center;
        }}
        
        .header h1 {{
            font-size: 2.5em;
            margin-bottom: 10px;
            font-weight: 700;
        }}
        
        .header .subtitle {{
            font-size: 1.1em;
            opacity: 0.9;
        }}
        
        .header .timestamp {{
            margin-top: 15px;
            font-size: 0.9em;
            opacity: 0.8;
        }}
        
        .summary {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            padding: 40px;
            background: #f8f9fa;
        }}
        
        .summary-card {{
            background: white;
            padding: 25px;
            border-radius: 12px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
            text-align: center;
            transition: transform 0.2s;
        }}
        
        .summary-card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        }}
        
        .summary-card .label {{
            font-size: 0.9em;
            color: #666;
            margin-bottom: 10px;
            text-transform: uppercase;
            letter-spacing: 1px;
        }}
        
        .summary-card .value {{
            font-size: 2.5em;
            font-weight: 700;
            color: #667eea;
        }}
        
        .content {{
            padding: 40px;
        }}
        
        .test-section {{
            margin-bottom: 40px;
            border: 1px solid #e0e0e0;
            border-radius: 12px;
            overflow: hidden;
        }}
        
        .test-header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px 30px;
            font-size: 1.3em;
            font-weight: 600;
        }}
        
        .test-body {{
            padding: 30px;
        }}
        
        .metrics {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }}
        
        .metric-card {{
            background: #f8f9fa;
            padding: 20px;
            border-radius: 8px;
            border-left: 4px solid #667eea;
        }}
        
        .metric-card .metric-name {{
            font-size: 0.9em;
            color: #666;
            margin-bottom: 8px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }}
        
        .metric-card .metric-value {{
            font-size: 2em;
            font-weight: 700;
            color: #333;
        }}
        
        .metric-card .metric-bar {{
            height: 8px;
            background: #e0e0e0;
            border-radius: 4px;
            margin-top: 10px;
            overflow: hidden;
        }}
        
        .metric-card .metric-bar-fill {{
            height: 100%;
            background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
            border-radius: 4px;
            transition: width 0.3s ease;
        }}
        
        .results-table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
        }}
        
        .results-table th {{
            background: #f8f9fa;
            padding: 15px;
            text-align: left;
            font-weight: 600;
            color: #333;
            border-bottom: 2px solid #667eea;
        }}
        
        .results-table td {{
            padding: 15px;
            border-bottom: 1px solid #e0e0e0;
        }}
        
        .results-table tr:hover {{
            background: #f8f9fa;
        }}
        
        .status-badge {{
            display: inline-block;
            padding: 4px 12px;
            border-radius: 12px;
            font-size: 0.85em;
            font-weight: 600;
        }}
        
        .status-pass {{
            background: #d4edda;
            color: #155724;
        }}
        
        .status-fail {{
            background: #f8d7da;
            color: #721c24;
        }}
        
        .status-skip {{
            background: #fff3cd;
            color: #856404;
        }}
        
        .footer {{
            background: #f8f9fa;
            padding: 30px;
            text-align: center;
            color: #666;
            font-size: 0.9em;
        }}
        
        .score-excellent {{ color: #28a745; }}
        .score-good {{ color: #17a2b8; }}
        .score-fair {{ color: #ffc107; }}
        .score-poor {{ color: #dc3545; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🎯 RAGAS Evaluation Report</h1>
            <div class="subtitle">Agent Quality Assessment Results</div>
            <div class="timestamp">Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</div>
        </div>
        
        <div class="summary">
            <div class="summary-card">
                <div class="label">Overall Score</div>
                <div class="value">{overall_avg:.2f}</div>
            </div>
            <div class="summary-card">
                <div class="label">Tests Run</div>
                <div class="value">{len(results_data)}</div>
            </div>
            <div class="summary-card">
                <div class="label">Total Questions</div>
                <div class="value">{sum(len(r['dataframe']) for r in results_data)}</div>
            </div>
        </div>
        
        <div class="content">
"""
    
    # Add each test section
    for result in results_data:
        df = result['dataframe']
        test_name = result['name']
        
        # Calculate metrics
        metrics = {}
        if 'faithfulness' in df.columns:
            metrics['Faithfulness'] = df['faithfulness'].mean()
        if 'answer_correctness' in df.columns:
            metrics['Answer Correctness'] = df['answer_correctness'].mean()
        if 'answer_relevancy' in df.columns:
            metrics['Answer Relevancy'] = df['answer_relevancy'].mean()
        
        html_content += f"""
            <div class="test-section">
                <div class="test-header">{test_name}</div>
                <div class="test-body">
                    <div class="metrics">
"""
        
        # Add metric cards
        for metric_name, metric_value in metrics.items():
            if pd.notna(metric_value):
                score_class = (
                    'score-excellent' if metric_value >= 0.8 else
                    'score-good' if metric_value >= 0.7 else
                    'score-fair' if metric_value >= 0.6 else
                    'score-poor'
                )
                html_content += f"""
                        <div class="metric-card">
                            <div class="metric-name">{metric_name}</div>
                            <div class="metric-value {score_class}">{metric_value:.3f}</div>
                            <div class="metric-bar">
                                <div class="metric-bar-fill" style="width: {metric_value * 100}%"></div>
                            </div>
                        </div>
"""
        
        html_content += """
                    </div>
                    
                    <table class="results-table">
                        <thead>
                            <tr>
                                <th>Question</th>
                                <th>Answer</th>
"""
        
        # Add column headers for available metrics
        for metric_name in metrics.keys():
            html_content += f"                                <th>{metric_name}</th>\n"
        
        html_content += """
                            </tr>
                        </thead>
                        <tbody>
"""
        
        # Add rows
        for idx, row in df.iterrows():
            html_content += f"""
                            <tr>
                                <td>{row.get('question', 'N/A')[:100]}...</td>
                                <td>{row.get('answer', 'N/A')[:100]}...</td>
"""
            for metric_name in metrics.keys():
                col_name = metric_name.lower().replace(' ', '_')
                value = row.get(col_name, float('nan'))
                if pd.notna(value):
                    html_content += f"                                <td>{value:.3f}</td>\n"
                else:
                    html_content += "                                <td>N/A</td>\n"
            
            html_content += "                            </tr>\n"
        
        html_content += """
                        </tbody>
                    </table>
                </div>
            </div>
"""
    
    html_content += f"""
        </div>
        
        <div class="footer">
            <p>Generated by RAGAS Evaluation Framework</p>
            <p>Project: Strands MCP-Based Learning Support Agent System</p>
        </div>
    </div>
</body>
</html>
"""
    
    # Write to file
    with open(output_file, 'w') as f:
        f.write(html_content)
    
    print(f"\n✅ HTML report generated: {output_file}")
    return output_file


def run_evaluations():
    """Run all RAGAS evaluations and collect results."""
    import nest_asyncio
    nest_asyncio.apply()
    
    from langchain_openai import ChatOpenAI, OpenAIEmbeddings
    
    # Configure LLM and embeddings to avoid async issues
    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
    embeddings = OpenAIEmbeddings()
    
    results_data = []
    
    # Test 1: Math Agent
    print("\n📊 Evaluating Math Agent...")
    math_dataset = Dataset.from_dict({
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
    
    result = evaluate(math_dataset, metrics=[faithfulness, answer_correctness, answer_relevancy], llm=llm, embeddings=embeddings)
    results_data.append({
        'name': 'Math Agent Evaluation',
        'dataframe': result.to_pandas()
    })
    
    # Test 2: Science Agent
    print("📊 Evaluating Science Agent...")
    science_dataset = Dataset.from_dict({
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
    
    result = evaluate(science_dataset, metrics=[faithfulness, answer_correctness, answer_relevancy], llm=llm, embeddings=embeddings)
    results_data.append({
        'name': 'Science Agent Evaluation',
        'dataframe': result.to_pandas()
    })
    
    # Test 3: Mixed Evaluation
    print("📊 Evaluating Mixed Responses...")
    mixed_dataset = Dataset.from_dict({
        "question": [
            "What is 100 + 200?",
            "Explain gravity",
        ],
        "answer": [
            "The answer is 300",
            "Gravity is a fundamental force of nature that attracts objects with mass toward each other.",
        ],
        "contexts": [
            ["Addition of 100 and 200"],
            ["Gravity is one of the four fundamental forces in physics"],
        ],
        "ground_truth": [
            "300",
            "Gravity is a fundamental force that attracts objects with mass.",
        ],
    })
    
    result = evaluate(mixed_dataset, metrics=[faithfulness, answer_correctness, answer_relevancy], llm=llm, embeddings=embeddings)
    results_data.append({
        'name': 'Mixed Agent Evaluation',
        'dataframe': result.to_pandas()
    })
    
    return results_data


if __name__ == "__main__":
    print("="*60)
    print("RAGAS HTML Report Generator")
    print("="*60)
    
    # Check for API key
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ Error: OPENAI_API_KEY not found in environment")
        print("   Please set it in your .env file")
        sys.exit(1)
    
    try:
        # Run evaluations
        results = run_evaluations()
        
        # Generate HTML report
        output_file = generate_html_report(results)
        
        print(f"\n🎉 Success! Open the report:")
        print(f"   {os.path.abspath(output_file)}")
        print(f"\nTo open in browser:")
        print(f"   macOS:   open {output_file}")
        print(f"   Linux:   xdg-open {output_file}")
        print(f"   Windows: start {output_file}")
        
    except Exception as e:
        print(f"\n❌ Error generating report: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
