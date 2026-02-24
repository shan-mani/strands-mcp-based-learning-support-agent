import unittest
from unittest.mock import patch, MagicMock

from agents.factory import create_agent


class TestFactory(unittest.TestCase):
    """Test cases for agent factory."""
    
    @patch('agents.factory.Agent')
    def test_create_agent_with_tools(self, mock_agent):
        mock_tool = MagicMock()
        prompt = "Test prompt"
        tools = [mock_tool]
        
        create_agent(prompt, tools)
        
        mock_agent.assert_called_once()
        call_kwargs = mock_agent.call_args[1]
        self.assertEqual(call_kwargs['system_prompt'], prompt)
        self.assertEqual(call_kwargs['tools'], tools)
        self.assertIsNotNone(call_kwargs['model'])
    
    @patch('agents.factory.Agent')
    def test_create_agent_without_tools(self, mock_agent):
        prompt = "Test prompt"
        
        create_agent(prompt)
        
        mock_agent.assert_called_once()
        call_kwargs = mock_agent.call_args[1]
        self.assertEqual(call_kwargs['system_prompt'], prompt)
        self.assertEqual(call_kwargs['tools'], [])
    
    @patch('agents.factory.Agent')
    def test_create_agent_uses_default_model(self, mock_agent):
        prompt = "Test prompt"
        
        create_agent(prompt)
        
        call_kwargs = mock_agent.call_args[1]
        self.assertIn('model', call_kwargs)
        self.assertIsNotNone(call_kwargs['model'])


if __name__ == '__main__':
    unittest.main()
