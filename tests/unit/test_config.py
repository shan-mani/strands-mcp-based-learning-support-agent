import unittest
from unittest.mock import patch
from config.settings import setup_logging, DEFAULT_MODEL
from config.prompts import (
    SUPERVISOR_PROMPT, 
    MATH_PROMPT, 
    SCIENCE_PROMPT, 
    SEARCH_PROMPT
)


class TestConfig(unittest.TestCase):
    """Test cases for configuration."""
    
    def test_prompts_are_strings(self):
        self.assertIsInstance(SUPERVISOR_PROMPT, str)
        self.assertIsInstance(MATH_PROMPT, str)
        self.assertIsInstance(SCIENCE_PROMPT, str)
        self.assertIsInstance(SEARCH_PROMPT, str)
    
    def test_prompts_not_empty(self):
        self.assertTrue(len(SUPERVISOR_PROMPT) > 0)
        self.assertTrue(len(MATH_PROMPT) > 0)
        self.assertTrue(len(SCIENCE_PROMPT) > 0)
        self.assertTrue(len(SEARCH_PROMPT) > 0)
    
    def test_supervisor_prompt_contains_tool_names(self):
        self.assertIn("math_tool", SUPERVISOR_PROMPT)
        self.assertIn("science_tool", SUPERVISOR_PROMPT)
        self.assertIn("search_tool", SUPERVISOR_PROMPT)
    
    def test_default_model_is_string(self):
        self.assertIsInstance(DEFAULT_MODEL, str)
        self.assertTrue(len(DEFAULT_MODEL) > 0)
    
    @patch('config.settings.logging')
    def test_setup_logging(self, mock_logging):
        setup_logging()
        mock_logging.basicConfig.assert_called_once()


if __name__ == '__main__':
    unittest.main()
