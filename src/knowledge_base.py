"""
knowledge_base.py
A small FAQ knowledge base for BrightCart Electronics.
This gets injected into the AI's instructions so it answers
from real company policy instead of guessing.
"""

FAQS = [
    {
        "question": "What is your return policy?",
        "answer": "Products can be returned within 15 days of delivery in their "
                   "original packaging. Refunds are processed within 5-7 business "
                   "days after the returned item is received.",
    },
    {
        "question": "How long does shipping take?",
        "answer": "Standard shipping takes 3-5 business days. Express shipping "
                   "takes 1-2 business days for an additional fee.",
    },
    {
        "question": "Do you offer warranty on electronics?",
        "answer": "All electronics come with a 1-year manufacturer warranty "
                   "covering manufacturing defects. Physical or water damage is "
                   "not covered.",
    },
    {
        "question": "How can I track my order?",
        "answer": "Once your order ships, you will receive a tracking link by "
                   "email. You can also give this assistant your order ID to "
                   "check the current status.",
    },
    {
        "question": "What payment methods do you accept?",
        "answer": "We accept all major credit/debit cards, UPI, net banking, and "
                   "wallets like Paytm and Google Pay.",
    },
    {
        "question": "How do I cancel my order?",
        "answer": "Orders can be cancelled free of charge as long as they have "
                   "not yet shipped. Go to 'My Orders' and select 'Cancel'.",
    },
]


def as_context_block() -> str:
    """Turns the FAQ list into plain text we can hand to the AI as reference."""
    lines = []
    for i, item in enumerate(FAQS, start=1):
        lines.append(f"{i}. Q: {item['question']}\n   A: {item['answer']}")
    return "\n".join(lines)