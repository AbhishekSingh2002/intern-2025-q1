import pytest
from unittest.mock import patch, MagicMock
import os
import sys
import json
import requests
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # Add src to path
from main import main, get_gemini_response

def test_get_gemini_response_success():
    # Test successful API response
    mock_response = MagicMock()
    mock_response.json.return_value = {
        'candidates': [{
            'content': {
                'parts': [{'text': 'Hello! I\'m Gemini 2.0 Flash.'}]
            }
        }]
    }
    mock_response.raise_for_status = MagicMock()
    
    with patch('requests.post', return_value=mock_response) as mock_post:
        response = get_gemini_response("Hello!", "test_key")
        assert "Hello! I'm Gemini 2.0 Flash" in response
        mock_post.assert_called_once()

def test_get_gemini_response_api_error():
    # Test API error handling
    with patch('requests.post') as mock_post:
        mock_post.side_effect = Exception("API Error")
        response = get_gemini_response("Hello!", "test_key")
        assert "Hello! I'm an AI assistant" in response

def test_get_gemini_response_no_api_key():
    # Test no API key provided
    response = get_gemini_response("Hello!", None)
    assert "Hello! I'm an AI assistant" in response

def test_main_with_api_key(capsys):
    # Mock successful API response
    mock_response = MagicMock()
    mock_response.json.return_value = {
        'candidates': [{
            'content': {
                'parts': [{'text': 'Hello from Gemini 2.0 Flash!'}]
            }
        }]
    }
    mock_response.raise_for_status = MagicMock()
    
    with patch.dict('os.environ', {'GEMINI_API_KEY': 'test_key'}), \
         patch('requests.post', return_value=mock_response) as mock_post:
        result = main()
        captured = capsys.readouterr()
        
        assert result == 0
        assert "Hello from Gemini 2.0 Flash!" in captured.out
        mock_post.assert_called_once()

def test_main_without_api_key(capsys):
    # Test main function without API key
    with patch.dict('os.environ', {}, clear=True):
        result = main()
        captured = capsys.readouterr()
        
        assert result == 0
        assert "GEMINI_API_KEY not found" in captured.out
        assert "Hello! I'm an AI assistant" in captured.out
