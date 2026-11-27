# Python LLM Chatbots

Simple command-line chatbots built in Python to practice local LLMs (Ollama) and cloud APIs (Google Gemini).

## Files
* **`LLM_chatbot/expense_bot.py`** — Local expense tracker using `qwen2.5:1.5b`. Extracts `Category | Amount` from messy sentences and calculates a live running total in Python.
* **`expensetax_BOT/bot.py`** — Tool-calling assistant using Gemini API with a live clock and 18% GST calculator.

## Quick Setup
1. Install dependencies:
   ```bash
   pip install ollama google-genai python-dotenv
   ```
2. Run the local expense bot (requires [Ollama](https://ollama.com)):
   ```bash
   ollama pull qwen2.5:1.5b
   python LLM_chatbot/expense_bot.py
   ```
3. Run the tax & clock bot (add `GEMINI_API_KEY` and `GEMINI_MODEL=gemini-3.8-flash` to a `.env` file first):
   ```bash
   python expensetax_BOT/bot.py
   ```
