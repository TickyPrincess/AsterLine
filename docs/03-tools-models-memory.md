# 03 — Tools, models, and memory

## Model selection basics

Pick by task constraints, not hype:

- Reasoning quality
- Latency
- Cost per call
- Tool-calling reliability
- Context window

## Tooling principles

- Keep tool interfaces small and explicit
- Validate every tool input and output
- Add timeouts and retries
- Log every call for debugging

## Memory strategy

Use layered memory:

- **Working memory:** current turn context
- **Session memory:** goals, temporary progress
- **Persistent memory:** stable user or system data

Do not store everything forever. Keep memory purposeful and compact.

## Observability

Track:

- Prompt + response traces
- Tool call success/failure
- Token usage and cost
- Latency per step

Without observability, agent systems become hard to trust.
