# graphsmith

`graphsmith` is a Python command-line tool that scaffolds LangGraph applications.

## Installation

```bash
pip install .
```

Install from PyPI:

```bash
pip install graphsmith
```

## Usage

Create a basic project:

```bash
graphsmith create my_app --template basic --llm openai
```

Create a multi-agent project with three sequential agents:

```bash
graphsmith create my_app --template multi_agent --agents 3 --llm openai
```

Use Ollama instead of OpenAI:

```bash
graphsmith create my_app --template basic --llm ollama
```

## Generated project customization

- Edit `config.py` to change the model name or provider configuration.
- Update `.env` with your API key or Ollama model settings.
- Modify `nodes.py` or files in `agents/` to add your application logic.
- Extend `graph.py` to add routing, tools, or more complex workflows.

## Build and upload to PyPI

Build the distribution files:

```bash
python -m pip install --upgrade build twine
python -m build
```

Validate the package metadata:

```bash
python -m twine check dist/*
```

Upload to TestPyPI:

```bash
python -m twine upload --repository testpypi dist/*
```

Upload to PyPI:

```bash
python -m twine upload dist/*
```
