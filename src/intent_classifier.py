"""
intent_classifier.py
Demonstrates "Structured Output (JSON)" from this week's topics.

Uses a Pydantic schema + LangChain's `with_structured_output` so the
model returns a validated JSON object instead of free text.
"""

from pydantic import BaseModel, Field
from typing import Literal
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

from src.config import GROQ_MODEL

INTENT_CLASSIFICATION_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are an intent classifier for a customer support system. "
            "Classify the customer's message into exactly one category: "
            "'order_status', 'billing', 'returns_warranty', 'shipping', "
            "'general_faq', or 'other'. Also decide if the message needs "
            "escalation to a human (true only for complaints, anger, or "
            "anything not answerable from a standard FAQ).",
        ),
        ("human", "{user_input}"),
    ]
)


class IntentResult(BaseModel):
    category: Literal[
        "order_status", "billing", "returns_warranty", "shipping", "general_faq", "other"
    ] = Field(description="Best-matching category for the customer's message")
    needs_escalation: bool = Field(
        description="True if this message should be escalated to a human agent"
    )


def get_classifier_chain(llm: ChatGroq = None):
    """Builds a small chain: prompt -> structured-output LLM."""
    if llm is None:
        llm = ChatGroq(model=GROQ_MODEL, temperature=0)
    structured_llm = llm.with_structured_output(IntentResult)
    return INTENT_CLASSIFICATION_PROMPT | structured_llm