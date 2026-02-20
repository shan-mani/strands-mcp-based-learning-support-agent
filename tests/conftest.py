# Centralized test configuration and fixtures
from unittest.mock import Mock
import sys

# Mock strands module with a tool decorator that returns the function unchanged
mock_strands = Mock()
mock_strands.tool = lambda f: f
mock_strands.Agent = Mock
sys.modules.setdefault('strands', mock_strands)
sys.modules.setdefault('strands_tools', Mock())
sys.modules.setdefault('strands_tools.calculator', Mock())
sys.modules.setdefault('strands_tools.mcp_client', Mock())
