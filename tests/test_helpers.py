import unittest
from utils.helpers import clean_response


class TestHelpers(unittest.TestCase):
    """Test cases for utility helper functions."""
    
    def test_clean_response_removes_thinking_tags(self):
        text = "<thinking>internal thoughts</thinking>The answer is 42"
        result = clean_response(text)
        self.assertEqual(result, "The answer is 42")
    
    def test_clean_response_removes_latex_inline(self):
        text = r"The result is \(x + y\) equals 5"
        result = clean_response(text)
        self.assertEqual(result, "The result is x + y equals 5")
    
    def test_clean_response_removes_latex_display(self):
        text = r"Formula: \[E = mc^2\]"
        result = clean_response(text)
        self.assertEqual(result, "Formula: E = mc^2")
    
    def test_clean_response_replaces_latex_symbols(self):
        text = r"5 \div 2 \times 3 \cdot 4"
        result = clean_response(text)
        self.assertEqual(result, "5 ÷ 2 × 3 · 4")
    
    def test_clean_response_removes_bold_markdown(self):
        text = "This is **bold** and __also bold__"
        result = clean_response(text)
        self.assertEqual(result, "This is bold and also bold")
    
    def test_clean_response_removes_italic_markdown(self):
        text = "This is *italic* text"
        result = clean_response(text)
        self.assertEqual(result, "This is italic text")
    
    def test_clean_response_complex_formatting(self):
        text = r"<thinking>calculating</thinking>**Answer:** \(2 \times 3\) = 6"
        result = clean_response(text)
        self.assertEqual(result, "Answer: 2 × 3 = 6")
    
    def test_clean_response_empty_string(self):
        result = clean_response("")
        self.assertEqual(result, "")
    
    def test_clean_response_strips_whitespace(self):
        text = "  answer  "
        result = clean_response(text)
        self.assertEqual(result, "answer")


if __name__ == '__main__':
    unittest.main()
