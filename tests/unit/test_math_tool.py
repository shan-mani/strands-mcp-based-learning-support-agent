import unittest
from unittest.mock import patch, MagicMock

from tools.math_tool import math_tool


class TestMathTool(unittest.TestCase):
    """Test cases for math tool."""
    
    @patch('agents.math_agent.get_math_agent')
    @patch('tools.math_tool.clean_response')
    @patch('tools.math_tool.validate_query')
    def test_math_tool_success(self, mock_validate, mock_clean, mock_get_agent):
        mock_validate.return_value = "What is 6 times 7?"
        mock_agent = MagicMock()
        mock_agent.return_value = "42"
        mock_get_agent.return_value = mock_agent
        mock_clean.return_value = "42"
        
        result = math_tool("What is 6 times 7?")
        
        self.assertIsInstance(result, str)
        self.assertTrue(result.startswith("SUCCESS:"))
        self.assertIn("42", result)
        mock_agent.assert_called_once_with("What is 6 times 7?")
    
    @patch('agents.math_agent.get_math_agent')
    @patch('tools.math_tool.clean_response')
    @patch('tools.math_tool.validate_query')
    def test_math_tool_empty_response(self, mock_validate, mock_clean, mock_get_agent):
        mock_validate.return_value = "What is 2 + 2?"
        mock_agent = MagicMock()
        mock_agent.return_value = ""
        mock_get_agent.return_value = mock_agent
        mock_clean.return_value = ""
        
        result = math_tool("What is 2 + 2?")
        
        self.assertIsInstance(result, str)
        self.assertTrue(result.startswith("FAILED:"))
    
    @patch('agents.math_agent.get_math_agent')
    @patch('tools.math_tool.validate_query')
    def test_math_tool_exception_handling(self, mock_validate, mock_get_agent):
        mock_validate.return_value = "What is 2 + 2?"
        mock_get_agent.side_effect = Exception("Test error")
        
        result = math_tool("What is 2 + 2?")
        
        self.assertIsInstance(result, str)
        self.assertTrue(result.startswith("FAILED:"))
    
    @patch('tools.math_tool.validate_query')
    def test_math_tool_invalid_input(self, mock_validate):
        from utils.exceptions import InvalidInputError
        mock_validate.side_effect = InvalidInputError("query cannot be empty")
        
        result = math_tool("")
        
        self.assertIsInstance(result, str)
        self.assertTrue(result.startswith("FAILED:"))
        self.assertIn("cannot be empty", result)


if __name__ == '__main__':
    unittest.main()
