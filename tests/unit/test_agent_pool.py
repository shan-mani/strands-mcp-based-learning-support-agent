import unittest
from unittest.mock import MagicMock
from agents.pool import AgentPool


class TestAgentPool(unittest.TestCase):
    """Test cases for AgentPool."""
    
    def setUp(self):
        """Clear the pool before each test."""
        AgentPool.clear_pool()
    
    def tearDown(self):
        """Clear the pool after each test."""
        AgentPool.clear_pool()
    
    def test_get_agent_creates_new_instance(self):
        """Test that get_agent creates a new instance if not cached."""
        mock_factory = MagicMock(return_value="test_agent")
        
        result = AgentPool.get_agent("test_key", mock_factory)
        
        self.assertEqual(result, "test_agent")
        mock_factory.assert_called_once()
    
    def test_get_agent_returns_cached_instance(self):
        """Test that get_agent returns cached instance on subsequent calls."""
        mock_factory = MagicMock(return_value="test_agent")
        
        result1 = AgentPool.get_agent("test_key", mock_factory)
        result2 = AgentPool.get_agent("test_key", mock_factory)
        
        self.assertEqual(result1, result2)
        mock_factory.assert_called_once()  # Should only be called once
    
    def test_get_agent_different_keys(self):
        """Test that different keys create different instances."""
        mock_factory1 = MagicMock(return_value="agent1")
        mock_factory2 = MagicMock(return_value="agent2")
        
        result1 = AgentPool.get_agent("key1", mock_factory1)
        result2 = AgentPool.get_agent("key2", mock_factory2)
        
        self.assertEqual(result1, "agent1")
        self.assertEqual(result2, "agent2")
        mock_factory1.assert_called_once()
        mock_factory2.assert_called_once()
    
    def test_clear_pool(self):
        """Test that clear_pool removes all cached instances."""
        mock_factory = MagicMock(return_value="test_agent")
        
        AgentPool.get_agent("test_key", mock_factory)
        AgentPool.clear_pool()
        AgentPool.get_agent("test_key", mock_factory)
        
        # Factory should be called twice (once before clear, once after)
        self.assertEqual(mock_factory.call_count, 2)
    
    def test_remove_agent(self):
        """Test that remove_agent removes a specific agent."""
        mock_factory1 = MagicMock(return_value="agent1")
        mock_factory2 = MagicMock(return_value="agent2")
        
        AgentPool.get_agent("key1", mock_factory1)
        AgentPool.get_agent("key2", mock_factory2)
        
        AgentPool.remove_agent("key1")
        
        # Getting key1 again should call factory again
        AgentPool.get_agent("key1", mock_factory1)
        # Getting key2 should use cached version
        AgentPool.get_agent("key2", mock_factory2)
        
        self.assertEqual(mock_factory1.call_count, 2)
        self.assertEqual(mock_factory2.call_count, 1)
    
    def test_get_agent_with_args(self):
        """Test that get_agent passes arguments to factory function."""
        mock_factory = MagicMock(return_value="test_agent")
        
        AgentPool.get_agent("test_key", mock_factory, "arg1", "arg2", kwarg1="value1")
        
        mock_factory.assert_called_once_with("arg1", "arg2", kwarg1="value1")


if __name__ == '__main__':
    unittest.main()
