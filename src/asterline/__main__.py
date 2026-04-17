from __future__ import annotations

import argparse
import platform
import sys
from dataclasses import dataclass


@dataclass(frozen=True)
class RoadmapStage:
    title: str
    description: str


ROADMAP: tuple[RoadmapStage, ...] = (
    RoadmapStage(
        "Foundations",
        "Understand what AI agents are, where they fail, and when to use them.",
    ),
    RoadmapStage(
        "Tooling",
        "Set up model providers, tool calling, memory strategy, and observability.",
    ),
    RoadmapStage(
        "Agent Patterns",
        "Implement planner-executor, retrieval agents, and multi-step workflows.",
    ),
    RoadmapStage(
        "Production",
        "Add evaluation, guardrails, cost controls, and deployment pipelines.",
    ),
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="asterline",
        description="AsterLine — your guide to the world of AI agents.",
    )
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("roadmap", help="Print the AsterLine learning roadmap.")
    subparsers.add_parser("check", help="Run a quick local environment check.")

    return parser


def run_roadmap() -> int:
    print("AsterLine Roadmap")
    print("=" * 16)
    for index, stage in enumerate(ROADMAP, start=1):
        print(f"{index}. {stage.title}")
        print(f"   {stage.description}")
    return 0


def run_check() -> int:
    print("AsterLine Environment Check")
    print("=" * 27)

    py_ok = sys.version_info >= (3, 10)
    os_name = platform.system()

    print(f"Python version: {platform.python_version()} {'✅' if py_ok else '❌'}")
    print(f"Operating system: {os_name}")

    if not py_ok:
        print("\nUpgrade to Python 3.10+ before continuing.")
        return 1

    print("\nEnvironment check complete. You are ready to build with AsterLine.")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "roadmap":
        return run_roadmap()
    if args.command == "check":
        return run_check()

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
