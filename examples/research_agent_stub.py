"""Minimal research-agent stub.

This is intentionally lightweight and framework-agnostic.
Replace `model_call` and `search_tool` with your own provider integrations.
"""

from __future__ import annotations


def model_call(prompt: str) -> str:
    # TODO: connect your LLM provider here
    return f"[MODEL OUTPUT PLACEHOLDER]\nPrompt was: {prompt}"


def search_tool(query: str) -> str:
    # TODO: connect your search API here
    return f"[SEARCH RESULT PLACEHOLDER] query={query}"


def run_research_agent(task: str) -> str:
    plan = model_call(f"Create a 3-step plan to solve: {task}")
    evidence = search_tool(task)
    synthesis = model_call(
        "Summarize this task and evidence into actionable output:\n"
        f"Task: {task}\n"
        f"Plan: {plan}\n"
        f"Evidence: {evidence}"
    )
    return synthesis


if __name__ == "__main__":
    output = run_research_agent("What is the best starting architecture for AI agents?")
    print(output)
