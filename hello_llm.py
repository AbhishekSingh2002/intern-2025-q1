#!/usr/bin/env python3
"""
A minimal script to demonstrate calling an LLM (Claude 3 Haiku) with secure API key management.
"""
import os
from dotenv import load_dotenv
from anthropic import Anthropic

def get_llm_greeting() -> str:
    """Get a greeting from Claude 3 Haiku."""
    load_dotenv()  # Load environment variables from .env
    
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY not found in environment variables")
    
    client = Anthropic(api_key=api_key)
    
    response = client.messages.create(
        model="claude-3-haiku-20240307",
        max_tokens=50,
        messages=[
            {"role": "user", "content": "Say hello in a friendly way!"}
        ]
    )
    
    return response.content[0].text

if __name__ == "__main__":
    try:
        greeting = get_llm_greeting()
        print(greeting)
    except Exception as e:
        print(f"Error: {str(e)}")
        exit(1)
