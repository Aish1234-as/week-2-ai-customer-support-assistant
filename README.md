# AI Customer Support Assistant (LangChain + Groq)

A CLI-based AI customer support assistant for a fictional online electronics retailer, **BrightCart Electronics**. Built with **LangChain** and **Groq** (Llama-based models) as part of the Week 2 assignment (Prompt Engineering & LangChain).

The assistant, "Nova", answers frequently asked customer questions (returns, shipping, billing, warranty, order status) in a professional, context-aware way, and can look up a live order status using a tool call.

## Features & Weekly Topics Covered

| Topic | Where it's implemented |
|---|---|
| System / User / Assistant prompts | src/prompts.py (ChatPromptTemplate) |
| Prompt Templates | src/prompts.py |
| Role Prompting | "Nova" persona defined in SYSTEM_PROMPT |
| Chain-of-Thought Prompting | Internal step-by-step reasoning instruction in SYSTEM_PROMPT (hidden from the customer) |
| Structured Output (JSON) | src/intent_classifier.py — classifies every message into a category + escalation flag using a Pydantic schema |
| Function Calling (Introduction) | src/tools.py — check_order_status tool, invoked automatically by the model |
| LangChain Architecture / Models | ChatGroq in src/main.py |
| Prompt Templates in LangChain | ChatPromptTemplate + MessagesPlaceholder |
| Output Parsers | with_structured_output (Pydantic parser) for the intent classifier |
| Chains | LCEL chains (prompt then llm) throughout |

## Project Structure

ai-customer-support-assistant/
- src/
  - config.py (Loads environment variables)
  - knowledge_base.py (Static FAQ knowledge base)
  - prompts.py (Prompt templates - system/user/assistant)
  - tools.py (Function-calling tool - order status lookup)
  - intent_classifier.py (Structured JSON output - intent classification)
  - main.py (CLI entry point)
- requirements.txt
- .env.example
- .gitignore
- README.md

## Setup Instructions

### 1. Clone the repository
git clone your-repo-url
cd ai-customer-support-assistant

### 2. Create a virtual environment (recommended)
python -m venv venv
venv\Scripts\Activate.ps1

(On Mac/Linux use: source venv/bin/activate)

### 3. Install dependencies
pip install -r requirements.txt

### 4. Configure environment variables
Create a .env file in the project root with:

GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=openai/gpt-oss-20b
COMPANY_NAME=BrightCart Electronics

Get a free Groq API key at: https://console.groq.com/keys

### 5. Run the assistant
python -m src.main

You'll see a prompt like:

=== BrightCart Electronics — AI Customer Support Assistant (Nova) ===
Type 'exit' or 'quit' to end the conversation.

You:

Try asking things like:
- What is your return policy?
- Can you check the status of order BC1001?
- Do you offer a warranty?
- exit (to quit)

## Notes

- The FAQ knowledge base (knowledge_base.py) is a small static list for demo purposes. In a production system this would be replaced with a real document store or vector database (RAG).
- The order-status tool (tools.py) uses a mock in-memory order table (BC1001, BC1002, BC1003) — swap this out for a real orders API or database in production.
- The assistant is instructed not to invent policies; if a question falls outside the knowledge base and tools, it tells the customer it will escalate to a human agent rather than guessing.s