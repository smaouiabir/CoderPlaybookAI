# test_coderplaybookai.py
"""
Tests for CoderPlaybookAI module.
"""

import unittest
from coderplaybookai import CoderPlaybookAI

class TestCoderPlaybookAI(unittest.TestCase):
    """Test cases for CoderPlaybookAI class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CoderPlaybookAI()
        self.assertIsInstance(instance, CoderPlaybookAI)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CoderPlaybookAI()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
