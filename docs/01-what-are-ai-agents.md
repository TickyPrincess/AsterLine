# 01 — What are AI agents?

An AI agent is a system that can:

1. Receive a goal
2. Plan or reason about steps
3. Use tools (APIs, databases, browsers, files)
4. Observe results
5. Decide what to do next

## Agent vs. chatbot

A chatbot mostly responds to one prompt at a time.
An agent can execute multi-step workflows and take actions in external systems.

## Core building blocks

- **Model**: reasoning engine (LLM)
- **Prompting strategy**: role, constraints, style, policies
- **Tools**: search, APIs, code execution, file I/O
- **Memory**: short-term context + optional long-term state
- **Guardrails**: safety, validation, fallback logic

## Common failure modes

- Hallucinated tool results
- Unbounded loops
- Poor tool selection
- Lack of observability
- Missing cost controls

Understanding these early saves huge debugging time later.
