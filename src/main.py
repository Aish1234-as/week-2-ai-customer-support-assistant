"""
main.py
CLI-based AI Customer Support Assistant built with LangChain + Groq.
"""

import sys
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage, SystemMessage

from src.config import GROQ_MODEL, COMPANY_NAME
from src.prompts import CHAT_PROMPT, SYSTEM_PROMPT, build_system_context
from src.tools import ALL_TOOLS
from src.intent_classifier import get_classifier_chain

TOOLS_BY_NAME = {t.name: t for t in ALL_TOOLS}


def build_chains():
    llm = ChatGroq(model=GROQ_MODEL, temperature=0.3)
    llm_with_tools = llm.bind_tools(ALL_TOOLS)
    main_chain = CHAT_PROMPT | llm_with_tools
    classifier_chain = get_classifier_chain(llm)
    return llm, main_chain, classifier_chain


def extract_text(content) -> str:
    """Normalizes model output into a plain string, whether it comes back
    as a plain string or as a list of structured blocks."""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, dict) and block.get("type") == "text":
                parts.append(block.get("text", ""))
            elif isinstance(block, str):
                parts.append(block)
        return "".join(parts)
    return str(content)


def run_tool_calls(ai_message):
    """Executes any tool calls requested by the model and returns ToolMessages."""
    tool_messages = []
    for call in ai_message.tool_calls:
        tool_fn = TOOLS_BY_NAME.get(call["name"])
        if not tool_fn:
            result = f"Tool '{call['name']}' is not available."
        else:
            result = tool_fn.invoke(call["args"])
        tool_messages.append(ToolMessage(content=str(result), tool_call_id=call["id"]))
    return tool_messages


def main():
    print(f"\n=== {COMPANY_NAME} — AI Customer Support Assistant (Nova) ===")
    print("Type 'exit' or 'quit' to end the conversation.\n")

    try:
        llm, main_chain, classifier_chain = build_chains()
    except Exception as e:
        print(f"Failed to initialize the assistant: {e}")
        sys.exit(1)

    chat_history = []
    system_context = build_system_context()

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nNova: Goodbye! Have a great day.")
            break

        if not user_input:
            continue
        if user_input.lower() in {"exit", "quit"}:
            print("Nova: Thanks for reaching out. Have a great day!")
            break

        try:
            intent = classifier_chain.invoke({"user_input": user_input})
            print(f"[debug] intent={intent.category} escalate={intent.needs_escalation}")
        except Exception:
            pass

        invoke_args = {**system_context, "chat_history": chat_history, "user_input": user_input}
        ai_message = main_chain.invoke(invoke_args)

        if getattr(ai_message, "tool_calls", None):
            tool_messages = run_tool_calls(ai_message)
            system_text = SYSTEM_PROMPT.format(**system_context)
            follow_up_messages = [
                SystemMessage(content=system_text),
                *chat_history,
                HumanMessage(content=user_input),
                ai_message,
                *tool_messages,
            ]
            final_response = llm.invoke(follow_up_messages)
            final_text = extract_text(final_response.content)
        else:
            final_text = extract_text(ai_message.content)

        print(f"Nova: {final_text}\n")

        chat_history.append(HumanMessage(content=user_input))
        chat_history.append(AIMessage(content=final_text))


if __name__ == "__main__":
    main()