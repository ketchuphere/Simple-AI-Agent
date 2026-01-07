# Simple AI Agent

This project demonstrates how to create a **simple AI agent** using LangChain and OpenAI.  
With just a few steps, you can have an AI agent that answers your questions directly from the terminal.

---

## Prerequisites

- Python 3.10+ installed
- OpenAI API key ([get it here](https://platform.openai.com/api-keys))

---

## Setup and Installation

1. **Open your terminal** and initialize the project:

```bash
uv init
Add required libraries:

bash
Copy code
uv add langchain langgraph python-dotenv langchain-openai
Add your OpenAI API key:
Create a .env file in your project folder with:

env
Copy code
OPENAI_API_KEY=your_api_key_here
Create main.py and write your simple AI agent code.
(Example code is provided in file.)

Running the Agent
Open terminal in your project folder

Run the agent:

bash
Copy code
uv run .\main.py
Start interacting with the AI:

vbnet
Copy code
You: What is Python?
AI: Python is a high-level, interpreted programming language known for its simp