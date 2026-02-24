import unittest
from unittest.mock import patch, MagicMock


class TestAgents(unittest.TestCase):
    """Test cases for agent creation functions."""
    
    @patch('agents.math_agent.create_agent')
    @patch('agents.math_agent.calculator')
    def test_get_math_agent(self, mock_calculator, mock_create_agent):
        from agents.math_agent import get_math_agent
        
        mock_agent = MagicMock()
        mock_create_agent.return_value = mock_agent
        
        result = get_math_agent()
        
        self.assertEqual(result, mock_agent)
        mock_create_agent.assert_called_once()
    
    @patch('agents.science_agent.create_agent')
    @patch('agents.science_agent.mcp_client')
    def test_get_science_agent(self, mock_mcp, mock_create_agent):
        from agents.science_agent import get_science_agent
        
        mock_agent = MagicMock()
        mock_create_agent.return_value = mock_agent
        
        result = get_science_agent()
        
        self.assertEqual(result, mock_agent)
        mock_create_agent.assert_called_once()
    
    @patch('agents.search_agent.create_agent')
    @patch('agents.search_agent.mcp_client')
    def test_get_search_agent(self, mock_mcp, mock_create_agent):
        from agents.search_agent import get_search_agent
        
        mock_agent = MagicMock()
        mock_create_agent.return_value = mock_agent
        
        result = get_search_agent()
        
        self.assertEqual(result, mock_agent)
        mock_create_agent.assert_called_once()
    
    @patch('agents.supervisor.create_agent')
    def test_get_supervisor_agent(self, mock_create_agent):
        from agents.supervisor import get_supervisor_agent
        from tools import math_tool, science_tool, search_tool
        
        mock_agent = MagicMock()
        mock_create_agent.return_value = mock_agent
        
        result = get_supervisor_agent()
        
        self.assertEqual(result, mock_agent)
        mock_create_agent.assert_called_once()
        # Verify the correct tools are passed
        call_args = mock_create_agent.call_args
        tools_passed = call_args[0][1]
        self.assertEqual(len(tools_passed), 3)
        # Verify the actual tool functions are passed
        self.assertIn(science_tool, tools_passed)
        self.assertIn(math_tool, tools_passed)
        self.assertIn(search_tool, tools_passed)


if __name__ == '__main__':
    unittest.main()
