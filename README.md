# Simple AI Application

A simple Python application that takes user queries and sends them to the OpenAI API to get AI-generated responses.

## Features

- Interactive command-line interface
- Integration with OpenAI's GPT-3.5-turbo model
- Environment variable configuration for API key security
- Error handling for API calls

## Setup

1. **Install dependencies:**
   ```bash
   pip install -e .
   ```

2. **Set up your OpenAI API key:**
   - Copy `.env.example` to `.env`
   - Replace `your_openai_api_key_here` with your actual OpenAI API key
   ```bash
   cp .env.example .env
   ```

3. **Get an OpenAI API key:**
   - Visit [OpenAI API Keys](https://platform.openai.com/api-keys)
   - Create a new API key
   - Add it to your `.env` file

## Usage

Run the application:
```bash
python main.py
```

- Type your questions or prompts when prompted
- Type `quit` or `exit` to end the session
- The AI will respond to your queries using OpenAI's API

## Example

```
Simple AI Application
Type 'quit' or 'exit' to end the session.

You: What is the capital of France?
AI: The capital of France is Paris.

You: quit
Goodbye!
```
