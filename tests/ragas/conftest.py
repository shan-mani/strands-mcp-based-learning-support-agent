"""
RAGAS-specific test fixtures and configuration.

This conftest is isolated from the main unit tests to keep
RAGAS dependencies and setup separate.
"""

import os
import pytest
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


@pytest.fixture(scope="session")
def setup_ragas_environment():
    """Setup environment variables and configuration for RAGAS tests."""
    required_vars = ["OPENAI_API_KEY"]
    
    missing_vars = [var for var in required_vars if not os.getenv(var)]
    if missing_vars:
        pytest.skip(f"Missing required environment variables: {', '.join(missing_vars)}")
    
    # Configure RAGAS to use sync mode
    import nest_asyncio
    nest_asyncio.apply()
    
    return True


@pytest.fixture(scope="session")
def ragas_llm():
    """Provide configured LLM for RAGAS tests."""
    from langchain_openai import ChatOpenAI
    return ChatOpenAI(model="gpt-3.5-turbo", temperature=0)


@pytest.fixture(scope="session")
def ragas_embeddings():
    """Provide configured embeddings for RAGAS tests."""
    from langchain_openai import OpenAIEmbeddings
    return OpenAIEmbeddings()


@pytest.fixture
def math_agent():
    """Fixture to provide math agent instance."""
    from agents import get_math_agent
    return get_math_agent()


@pytest.fixture
def science_agent():
    """Fixture to provide science agent instance."""
    from agents import get_science_agent
    return get_science_agent()


@pytest.fixture
def search_agent():
    """Fixture to provide search agent instance."""
    from agents import get_search_agent
    return get_search_agent()


@pytest.fixture
def supervisor_agent():
    """Fixture to provide supervisor agent instance."""
    from agents import get_supervisor_agent
    return get_supervisor_agent()


def run_agent_query(agent, query: str) -> str:
    """
    Helper function to run a query through an agent and extract the response.
    
    Args:
        agent: The agent instance to query
        query: The question/query string
        
    Returns:
        The agent's response as a string
    """
    try:
        response = agent(query)
        from utils import clean_response
        return clean_response(str(response))
    except Exception as e:
        return f"Error: {str(e)}"


@pytest.fixture
def run_math_queries(math_agent):
    """Fixture to run multiple queries through math agent."""
    def _run_queries(questions: list) -> list:
        return [run_agent_query(math_agent, q) for q in questions]
    return _run_queries


@pytest.fixture
def run_science_queries(science_agent):
    """Fixture to run multiple queries through science agent."""
    def _run_queries(questions: list) -> list:
        return [run_agent_query(science_agent, q) for q in questions]
    return _run_queries


@pytest.fixture
def run_search_queries(search_agent):
    """Fixture to run multiple queries through search agent."""
    def _run_queries(questions: list) -> list:
        return [run_agent_query(search_agent, q) for q in questions]
    return _run_queries


@pytest.fixture
def run_supervisor_queries(supervisor_agent):
    """Fixture to run multiple queries through supervisor agent."""
    def _run_queries(questions: list) -> list:
        return [run_agent_query(supervisor_agent, q) for q in questions]
    return _run_queries


@pytest.fixture
def ragas_thresholds():
    """Define acceptable thresholds for RAGAS metrics."""
    return {
        "math": {
            "faithfulness": 0.8,
            "answer_correctness": 0.9,
            "answer_relevancy": 0.8,
            "context_precision": 0.7,
        },
        "science": {
            "faithfulness": 0.7,
            "answer_correctness": 0.7,
            "answer_relevancy": 0.8,
            "context_precision": 0.7,
        },
        "search": {
            "faithfulness": 0.6,
            "answer_correctness": 0.6,
            "answer_relevancy": 0.7,
            "context_precision": 0.6,
        },
    }
