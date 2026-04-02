"""Command-line entry point for graphsmith."""

from __future__ import annotations

import argparse

from graphsmith.core.generator import create_project


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="graphsmith",
        description="Scaffold LangGraph applications.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    create_parser = subparsers.add_parser(
        "create",
        help="Create a new LangGraph project.",
    )
    create_parser.add_argument("project_name", help="Name of the project directory.")
    create_parser.add_argument(
        "template_alias",
        nargs="?",
        choices=("basic", "agent", "multi_agent"),
        help="Optional shorthand template selector. Use 'agent' as an alias for 'multi_agent'.",
    )
    create_parser.add_argument(
        "agent_count_alias",
        nargs="?",
        type=int,
        help="Optional shorthand agent count when using the positional 'agent' template alias.",
    )
    create_parser.add_argument(
        "--template",
        choices=("basic", "multi_agent"),
        default="basic",
        help="Template to use for scaffolding.",
    )
    create_parser.add_argument(
        "--agents",
        type=int,
        default=2,
        help="Number of agents for the multi_agent template.",
    )
    create_parser.add_argument(
        "--llm",
        choices=("openai", "ollama"),
        default="openai",
        help="LLM provider for the generated project.",
    )
    return parser


def _normalize_create_args(args: argparse.Namespace, parser: argparse.ArgumentParser) -> None:
    if not args.template_alias:
        return

    alias_template = "multi_agent" if args.template_alias == "agent" else args.template_alias

    if args.template != "basic" and args.template != alias_template:
        parser.error("Do not mix positional template shorthand with a different --template value.")

    args.template = alias_template

    if args.agent_count_alias is not None:
        if alias_template != "multi_agent":
            parser.error("A positional agent count is only valid with the 'agent' or 'multi_agent' template.")
        if args.agents != 2 and args.agents != args.agent_count_alias:
            parser.error("Do not mix positional agent count with a different --agents value.")
        args.agents = args.agent_count_alias


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "create":
        _normalize_create_args(args, parser)
        create_project(
            project_name=args.project_name,
            template_name=args.template,
            llm_provider=args.llm,
            agent_count=args.agents,
        )


if __name__ == "__main__":
    main()
