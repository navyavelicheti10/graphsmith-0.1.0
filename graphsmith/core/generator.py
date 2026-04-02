"""Project generation logic for graphsmith."""

from __future__ import annotations

from importlib import resources
from pathlib import Path

from graphsmith.core.prompts import LLM_CONFIG
from graphsmith.core.template_engine import render_text, should_render
from graphsmith.utils.file_utils import copy_directory, remove_path


def create_project(
    project_name: str,
    template_name: str = "basic",
    llm_provider: str = "openai",
    agent_count: int = 2,
) -> None:
    if template_name == "multi_agent" and agent_count < 1:
        raise ValueError("--agents must be at least 1 for the multi_agent template.")

    if llm_provider not in LLM_CONFIG:
        raise ValueError(f"Unsupported llm provider: {llm_provider}")

    destination = Path(project_name).resolve()
    if destination.exists():
        raise FileExistsError(f"Destination already exists: {destination}")

    template_ref = resources.files("graphsmith").joinpath("templates", template_name)
    with resources.as_file(template_ref) as template_root:
        copy_directory(Path(template_root), destination)

    replacements = _build_replacements(
        project_name=project_name,
        template_name=template_name,
        llm_provider=llm_provider,
        agent_count=agent_count,
    )
    _render_project_files(destination, replacements)
    _write_provider_files(destination, llm_provider)

    if template_name == "multi_agent":
        _generate_multi_agent_files(destination, llm_provider, agent_count)

    print(
        f"Project '{project_name}' created successfully using the "
        f"'{template_name}' template with '{llm_provider}'."
    )
def _build_replacements(
    project_name: str,
    template_name: str,
    llm_provider: str,
    agent_count: int,
) -> dict[str, str]:
    llm_settings = LLM_CONFIG[llm_provider]
    return {
        "PROJECT_NAME": project_name,
        "TEMPLATE_NAME": template_name,
        "LLM_PROVIDER": llm_provider,
        "LLM_IMPORT": llm_settings["import_line"],
        "MODEL_CLASS": llm_settings["model_class"],
        "DEFAULT_MODEL": llm_settings["default_model"],
        "ENV_CONTENT": "\n".join(llm_settings["env_lines"]),
        "AGENT_COUNT": str(agent_count),
    }


def _render_project_files(project_dir: Path, replacements: dict[str, str]) -> None:
    for path in project_dir.rglob("*"):
        if path.is_file() and should_render(path):
            content = path.read_text(encoding="utf-8")
            path.write_text(render_text(content, replacements), encoding="utf-8")


def _generate_multi_agent_files(
    project_dir: Path,
    llm_provider: str,
    agent_count: int,
) -> None:
    agents_dir = project_dir / "agents"
    placeholder = agents_dir / "agent_placeholder.py"
    remove_path(placeholder)

    init_file = agents_dir / "__init__.py"
    init_file.write_text('"""Generated agent modules."""\n', encoding="utf-8")

    for index in range(1, agent_count + 1):
        agent_file = agents_dir / f"agent_{index}.py"
        agent_file.write_text(_agent_module_content(index), encoding="utf-8")

    graph_file = project_dir / "graph.py"
    graph_file.write_text(_multi_agent_graph_content(agent_count), encoding="utf-8")

    readme_file = project_dir / "README.md"
    readme_file.write_text(_multi_agent_readme_content(agent_count), encoding="utf-8")


def _write_provider_files(project_dir: Path, llm_provider: str) -> None:
    config_file = project_dir / "config.py"
    config_file.write_text(_config_content(llm_provider), encoding="utf-8")

    env_file = project_dir / ".env"
    env_file.write_text(_env_content(llm_provider), encoding="utf-8")


def _agent_module_content(index: int) -> str:
    return f'''"""Agent {index} implementation."""\n\nfrom __future__ import annotations\n\nfrom config import get_model\nfrom state import GraphState\n\n\ndef agent_{index}(state: GraphState) -> GraphState:\n    model = get_model()\n    message = state["message"]\n    response = model.invoke(\n        f"Agent {index} received this message: {{message}}\\nImprove it and return the updated text."\n    )\n    content = getattr(response, "content", response)\n    return {{"message": str(content)}}\n'''


def _multi_agent_graph_content(agent_count: int) -> str:
    import_lines = "\n".join(
        f"from agents.agent_{index} import agent_{index}" for index in range(1, agent_count + 1)
    )
    node_lines = "\n".join(
        f'    workflow.add_node("agent_{index}", agent_{index})' for index in range(1, agent_count + 1)
    )
    edge_block = '    workflow.add_edge(START, "agent_1")'

    for index in range(1, agent_count):
        edge_block += f'\n    workflow.add_edge("agent_{index}", "agent_{index + 1}")'
    edge_block += f'\n    workflow.add_edge("agent_{agent_count}", END)'

    return f'''"""Sequential multi-agent graph definition."""\n\nfrom __future__ import annotations\n\nfrom langgraph.graph import END, START, StateGraph\n\nfrom state import GraphState\n{import_lines}\n\n\ndef build_graph():\n    workflow = StateGraph(GraphState)\n{node_lines}\n{edge_block}\n    return workflow.compile()\n\n\ngraph = build_graph()\n'''


def _config_content(llm_provider: str) -> str:
    llm_settings = LLM_CONFIG[llm_provider]
    if llm_provider == "openai":
        model_args = 'api_key=os.getenv("OPENAI_API_KEY"), model=os.getenv("OPENAI_MODEL", "gpt-4o-mini")'
    else:
        model_args = 'base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"), model=os.getenv("OLLAMA_MODEL", "llama3.1")'

    return f'''"""LLM configuration for the generated project."""\n\nfrom __future__ import annotations\n\nimport os\n\nfrom dotenv import load_dotenv\n\n{llm_settings["import_line"]}\n\nload_dotenv()\n\n\ndef get_model():\n    return {llm_settings["model_class"]}({model_args})\n'''


def _env_content(llm_provider: str) -> str:
    return "\n".join(LLM_CONFIG[llm_provider]["env_lines"]) + "\n"


def _multi_agent_readme_content(agent_count: int) -> str:
    return f"""# Multi-Agent LangGraph App\n\nThis project was generated with `graphsmith`.\n\n## Run\n\n```bash\npip install -r requirements.txt\npython main.py\n```\n\n## Customize\n\n- Edit `agents/agent_*.py` to change each agent's behavior.\n- Update `config.py` and `.env` to change the model configuration.\n- Extend `graph.py` if you want to add routing or branching.\n\nThis scaffold currently includes {agent_count} sequential agents.\n"""
