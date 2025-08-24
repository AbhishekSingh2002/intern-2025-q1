# Q1: Hello LLM

A minimal Python script that demonstrates calling an LLM (Anthropic Claude 3 Haiku) with secure API key management.

## Setup

1. Clone this repository
2. Install dependencies:
   ```bash
   pip install python-dotenv anthropic
   ```
3. Create a `.env` file with your API key:
   ```
   ANTHROPIC_API_KEY=your_api_key_here
   ```

## Usage

```bash
python hello_llm.py
```

## Demo
[![Run on Replit](https://replit.com/badge/github/yourusername/intern-2025-q1)](https://replit.com/new/github/yourusername/intern-2025-q1)

## Security Note
- Never commit your `.env` file or API keys
- `.env` is included in `.gitignore` to prevent accidental commits
