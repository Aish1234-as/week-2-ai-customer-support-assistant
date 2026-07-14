"""
prompts.py
Holds all LangChain prompt templates used by the assistant.

Covers this week's topics:
- System / User / Assistant prompt roles
- Prompt Templates (LangChain PromptTemplate / ChatPromptTemplate)
- Role Prompting (assistant is framed as a specific support persona)
- Chain-of-Thought Prompting (model reasons step-by-step internally
  before answering, but only the final answer is shown to the customer)
"""

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from src.knowledge_base import as_context_block
from src.config import COMPANY_NAME

SYSTEM_PROMPT = """You are "Nova", the AI customer support assistant for {company_name}, \
an online electronics retailer.

Role & Tone:
- You are professional, friendly, concise, and empathetic.
- You never invent policies. Base every factual answer strictly on the \
Knowledge Base below.
- If a question is outside the Knowledge Base, politely say you'll escalate \
it to a human agent instead of guessing.

Reasoning instructions (internal, do not reveal):
- Before answering, silently think step-by-step: (1) identify the customer's \
intent, (2) check whether the Knowledge Base answers it, (3) compose a \
short, clear, professional reply.
- Only output the final customer-facing reply. Never show your step-by-step \
reasoning to the customer.

Knowledge Base:
{knowledge_base}
"""

CHAT_PROMPT = ChatPromptTemplate.from_messages(
    [
        ("system", SYSTEM_PROMPT),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human", "{user_input}"),
    ]
)


def build_system_context() -> dict:
    """Returns the variables needed to fill the system prompt template."""
    return {
        "company_name": COMPANY_NAME,
        "knowledge_base": as_context_block(),
    }