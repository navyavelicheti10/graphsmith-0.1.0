"""Entry point for the generated basic LangGraph app."""

from __future__ import annotations

from dotenv import load_dotenv

from graph import graph


def main() -> None:
    load_dotenv()
    result = graph.invoke({"message": "Write a short hello from {{PROJECT_NAME}}."})
    print(result["message"])


if __name__ == "__main__":
    main()
