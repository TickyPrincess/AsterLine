# AsterLine

> **Your guide to the world of AI agents.**

AsterLine is an open, practical repository for learning, building, and shipping AI agents.
It combines a clean knowledge base with a small working CLI so the project is useful from day one.

---

## Why this repo exists

AI agents are powerful, but most people get stuck between theory and production.
AsterLine gives you a clear path:

- Understand core agent concepts quickly
- See practical architecture patterns
- Use templates and examples you can extend
- Grow the repo over time with real implementations

---

## What’s inside

```text
AsterLine/
├── docs/                     # Learning guides and practical notes
├── examples/                 # Starter examples (expand over time)
├── src/asterline/            # Working Python package + CLI
├── tests/                    # Basic tests for reliability
├── .github/workflows/ci.yml  # CI pipeline
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── ROADMAP.md
└── README.md
```

---

## Quick start

### 1) Clone

```bash
git clone https://github.com/<your-username>/AsterLine.git
cd AsterLine
```

### 2) Run without installation

```bash
PYTHONPATH=src python3 -m asterline roadmap
PYTHONPATH=src python3 -m asterline check
```

### 3) (Optional) Install locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
asterline roadmap
```

---

## Development

Run tests:

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

---

## Learning path

Start here:

1. [`docs/01-what-are-ai-agents.md`](docs/01-what-are-ai-agents.md)
2. [`docs/02-agent-architecture.md`](docs/02-agent-architecture.md)
3. [`docs/03-tools-models-memory.md`](docs/03-tools-models-memory.md)
4. [`docs/04-build-your-first-agent.md`](docs/04-build-your-first-agent.md)

Then follow the full evolution plan in [`ROADMAP.md`](ROADMAP.md).

---

## Vision

AsterLine is designed as a long-term project:

- **Beginner friendly** docs
- **Production-minded** patterns
- **Open source** collaboration
- **Continuous expansion** into real agent systems

If you want to build this into a serious AI agent hub, this repository is the right base.

---

## License

MIT — see [LICENSE](LICENSE).
