import unittest
from unittest.mock import patch, MagicMock

from tools.science_tool import science_tool


class TestScienceTool(unittest.TestCase):
    """Test cases for science tool."""
    
    @patch('tools.science_tool.get_science_agent')
    @patch('tools.science_tool.clean_response')
    def test_science_tool_success(self, mock_clean, mock_get_agent):
        mock_agent = MagicMock()
        mock_agent.return_value = "Water boils at 100°C"
        mock_get_agent.return_value = mock_agent
        mock_clean.return_value = "Water boils at 100°C"
        
        result = science_tool("What is the boiling point of water?")
        
        self.assertIsInstance(result, str)
        self.assertTrue(result.startswith("SUCCESS:"))
        self.assertIn("100°C", result)
        mock_agent.assert_called_once_with("What is the boiling point of water?")
    
    @patch('tools.science_tool.get_science_agent')
    @patch('tools.science_tool.clean_response')
    def test_science_tool_empty_response(self, mock_clean, mock_get_agent):
        mock_agent = MagicMock()
        mock_agent.return_value = ""
        mock_get_agent.return_value = mock_agent
        mock_clean.return_value = ""
        
        result = science_tool("What is photosynthesis?")
        
        self.assertIsInstance(result, str)
        self.assertTrue(result.startswith("FAILED:"))
    
    @patch('tools.science_tool.get_science_agent')
    def test_science_tool_exception_handling(self, mock_get_agent):
        mock_get_agent.side_effect = Exception("Test error")
        
        result = science_tool("What is gravity?")
        
        self.assertIsInstance(result, str)
        self.assertTrue(result.startswith("FAILED:"))


if __name__ == '__main__':
    unittest.main()
