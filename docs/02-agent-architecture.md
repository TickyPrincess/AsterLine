# 02 — Agent architecture patterns

## 1) Planner → Executor

The planner creates tasks.
The executor performs tasks and returns results.

**Best for:** complex workflows with clear sub-steps.

## 2) ReAct loop

The model alternates between reasoning and acting:

- Think
- Call tool
- Observe output
- Think again

**Best for:** dynamic environments and uncertain paths.

## 3) Router + specialists

A router sends a request to specialized agents:

- Research agent
- Code agent
- Ops agent
- QA agent

**Best for:** multi-domain systems and scale.

## 4) Human-in-the-loop

Critical actions require human approval.

**Best for:** high-risk domains (finance, legal, healthcare, production ops).

## Recommended starting architecture

For most teams: **Planner + Tools + Human approval for risky actions + Logs**.
This gives good flexibility while staying safe and debuggable.
