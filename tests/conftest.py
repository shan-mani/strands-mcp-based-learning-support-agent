# Centralized test configuration and fixtures for unit tests
from unittest.mock import Mock
import sys
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Mock strands module with a tool decorator that returns the function unchanged
mock_strands = Mock()
mock_strands.tool = lambda f: f
mock_strands.Agent = Mock
sys.modules.setdefault('strands', mock_strands)
sys.modules.setdefault('strands_tools', Mock())
sys.modules.setdefault('strands_tools.calculator', Mock())
sys.modules.setdefault('strands_tools.mcp_client', Mock())
