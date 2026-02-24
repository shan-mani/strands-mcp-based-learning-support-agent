import unittest
from utils.validation import validate_query
from utils.exceptions import InvalidInputError


class TestValidation(unittest.TestCase):
    """Test cases for input validation utilities."""
    
    def test_validate_query_valid_input(self):
        """Test validation with valid input."""
        result = validate_query("What is 2 + 2?")
        self.assertEqual(result, "What is 2 + 2?")
    
    def test_validate_query_strips_whitespace(self):
        """Test that validation strips leading/trailing whitespace."""
        result = validate_query("  What is 2 + 2?  ")
        self.assertEqual(result, "What is 2 + 2?")
    
    def test_validate_query_none_input(self):
        """Test validation with None input."""
        with self.assertRaises(InvalidInputError) as context:
            validate_query(None)
        self.assertIn("cannot be None", str(context.exception))
    
    def test_validate_query_empty_string(self):
        """Test validation with empty string."""
        with self.assertRaises(InvalidInputError) as context:
            validate_query("")
        self.assertIn("cannot be empty", str(context.exception))
    
    def test_validate_query_whitespace_only(self):
        """Test validation with whitespace-only string."""
        with self.assertRaises(InvalidInputError) as context:
            validate_query("   ")
        self.assertIn("cannot be empty", str(context.exception))
    
    def test_validate_query_non_string_input(self):
        """Test validation with non-string input."""
        with self.assertRaises(InvalidInputError) as context:
            validate_query(123)
        self.assertIn("must be a string", str(context.exception))
    
    def test_validate_query_max_length(self):
        """Test validation with input exceeding max length."""
        long_query = "a" * 10001
        with self.assertRaises(InvalidInputError) as context:
            validate_query(long_query)
        self.assertIn("exceeds maximum length", str(context.exception))
    
    def test_validate_query_custom_param_name(self):
        """Test validation with custom parameter name."""
        with self.assertRaises(InvalidInputError) as context:
            validate_query(None, "custom_param")
        self.assertIn("custom_param", str(context.exception))


if __name__ == '__main__':
    unittest.main()
