import unittest
from unittest.mock import patch, MagicMock

from tools.search_tool import search_tool


class TestSearchTool(unittest.TestCase):
    """Test cases for search tool."""
    
    @patch('agents.search_agent.get_search_agent')
    @patch('tools.search_tool.clean_response')
    @patch('tools.search_tool.validate_query')
    def test_search_tool_success(self, mock_validate, mock_clean, mock_get_agent):
        mock_validate.return_value = "latest news"
        mock_agent = MagicMock()
        mock_agent.return_value = "Search results found"
        mock_get_agent.return_value = mock_agent
        mock_clean.return_value = "Search results found"
        
        result = search_tool("latest news")
        
        self.assertIsInstance(result, str)
        self.assertTrue(result.startswith("SUCCESS:"))
        self.assertIn("Search results found", result)
        mock_agent.assert_called_once()
    
    @patch('agents.search_agent.get_search_agent')
    @patch('tools.search_tool.clean_response')
    @patch('tools.search_tool.validate_query')
    def test_search_tool_empty_response(self, mock_validate, mock_clean, mock_get_agent):
        mock_validate.return_value = "test query"
        mock_agent = MagicMock()
        mock_agent.return_value = ""
        mock_get_agent.return_value = mock_agent
        mock_clean.return_value = ""
        
        result = search_tool("test query")
        
        self.assertIsInstance(result, str)
        self.assertTrue(result.startswith("FAILED:"))
    
    @patch('agents.search_agent.get_search_agent')
    @patch('tools.search_tool.validate_query')
    def test_search_tool_exception_handling(self, mock_validate, mock_get_agent):
        mock_validate.return_value = "test query"
        mock_get_agent.side_effect = Exception("Test error")
        
        result = search_tool("test query")
        
        self.assertIsInstance(result, str)
        self.assertTrue(result.startswith("FAILED:"))
    
    @patch('agents.search_agent.get_search_agent')
    @patch('tools.search_tool.clean_response')
    @patch('tools.search_tool.validate_query')
    def test_search_tool_url_encoding(self, mock_validate, mock_clean, mock_get_agent):
        mock_validate.return_value = "test query with spaces"
        mock_agent = MagicMock()
        mock_agent.return_value = "results"
        mock_get_agent.return_value = mock_agent
        mock_clean.return_value = "results"
        
        search_tool("test query with spaces")
        
        # Verify agent was called with properly formatted prompt
        self.assertTrue(mock_agent.called)
        call_args = mock_agent.call_args[0][0]
        self.assertIn("https://html.duckduckgo.com/html/", call_args)
        # Verify URL encoding - spaces should be encoded as + or %20
        self.assertTrue("q=test+query" in call_args or "q=test%20query" in call_args,
                       "Query parameters should be URL encoded")
    
    @patch('tools.search_tool.validate_query')
    def test_search_tool_invalid_input(self, mock_validate):
        from utils.exceptions import InvalidInputError
        mock_validate.side_effect = InvalidInputError("query cannot be empty")
        
        result = search_tool("")
        
        self.assertIsInstance(result, str)
        self.assertTrue(result.startswith("FAILED:"))
        self.assertIn("cannot be empty", result)


if __name__ == '__main__':
    unittest.main()
