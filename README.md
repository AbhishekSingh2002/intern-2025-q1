# Hello LLM - Google Gemini Demo

A Python application that demonstrates secure interaction with Google's Gemini model using environment variables for API key management.

## 🚀 Features

- Secure API key management using environment variables
- Simple interface to interact with Google's Gemini
- Error handling for missing configurations
- Well-structured project layout

## 📦 Project Structure

```
intern-2025-q1/
├── .env.example         # Example environment variables
├── .gitignore          # Git ignore file
├── README.md           # This file
├── requirements.txt    # Project dependencies
├── hello_llm.py        # Main script to interact with Google Gemini
└── src/
    └── main.py         # (Future) Main application code
```

## 🛠️ Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/AbhishekSingh2002/intern-2025-q1.git
   cd intern-2025-q1
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables**
   - Copy `.env.example` to `.env`
   - Add your Anthropic API key to the `.env` file:
     ```
     GOOGLE_API_KEY=your_api_key_here
     ```

## 🚀 Usage

Run the script to get a greeting from Google's Gemini:

```bash
python hello_llm.py
```

### Expected Output
```
Hello! How can I assist you today? 😊
```

## 🔧 Dependencies

- Python 3.8+
- python-dotenv
- google-generativeai

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

```bash
python hello_llm.py
```

## Security Note
- Never commit your `.env` file or API keys
- `.env` is included in `.gitignore` to prevent accidental commits
