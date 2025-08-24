"""Tests for hello_llm.py"""
import unittest
from unittest.mock import patch, MagicMock
from hello_llm import get_llm_greeting

class TestHelloLLM(unittest.TestCase):
    @patch('hello_llm.Anthropic')
    @patch('hello_llm.load_dotenv')
    @patch.dict('os.environ', {'ANTHROPIC_API_KEY': 'test_key'})
    def test_get_llm_greeting(self, mock_load_dotenv, mock_anthropic):
        # Setup mock response
        mock_client = MagicMock()
        mock_message = MagicMock()
        mock_message.content = [MagicMock(text="Hello there! How can I assist you today?")]
        mock_client.messages.create.return_value = mock_message
        mock_anthropic.return_value = mock_client
        
        # Call the function
        result = get_llm_greeting()
        
        # Assertions
        self.assertIsInstance(result, str)
        mock_load_dotenv.assert_called_once()
        mock_anthropic.assert_called_once_with(api_key='test_key')
        mock_client.messages.create.assert_called_once()
        
    @patch('hello_llm.load_dotenv')
    @patch.dict('os.environ', {}, clear=True)
    def test_missing_api_key(self, mock_load_dotenv):
        with self.assertRaises(ValueError) as context:
            get_llm_greeting()
        self.assertEqual(str(context.exception), "ANTHROPIC_API_KEY not found in environment variables")

if __name__ == '__main__':
    unittest.main()
