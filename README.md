## ai-agent

An AI-powered coding agent that plans and invokes sandboxed file operations against a demo workspace (the `calculator` app). It uses Google's `google-genai` SDK to reason over your prompt and selectively call tools to list files, read/write files, and run Python scripts.

### Features
- Tool-driven agent with function calling via `google-genai`
- Sandboxed file operations scoped to a working directory (`calculator`)
- Execute Python files with optional CLI args and capture output
- Included demo project: a CLI calculator with JSON output

### Project structure
```text
ai-agent/
├─ main.py                 # Agent entrypoint (Gemini client + loop)
├─ call_function.py        # Routes model tool calls to safe local functions
├─ config.py               # Global config (e.g., read size limits)
├─ functions/              # Tool implementations + schemas
│  ├─ get_files_info.py    # List directory contents
│  ├─ get_file_content.py  # Read a file with size limit
│  ├─ write_file.py        # Safely write/create files
│  └─ run_python_file.py   # Run a Python file with args
├─ calculator/             # Demo app workspace (agent’s working dir)
│  ├─ main.py              # Calculator CLI entrypoint
│  └─ pkg/
│     ├─ calculator.py     # Infix expression evaluator
│     └─ render.py         # JSON formatter for outputs
├─ pyproject.toml          # Dependencies
├─ test_functions.py       # Quick function-level tests/demos
└─ README.md               # This file
```

### Requirements
- Python 3.11+
- A Google AI Studio API key exposed as `GEMINI_API_KEY`
- macOS/Linux shell (examples use zsh/bash)

### Setup
Create and activate a virtual environment, then install deps.
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

Alternatively, using `uv` (if installed):
```bash
uv venv
source .venv/bin/activate
uv pip install .
```

Create a `.env` in the repo root with your key:
```bash
cat > .env << 'EOF'
GEMINI_API_KEY=your_api_key_here
EOF
```

### Running the agent
Pass a natural-language prompt. Optional `--verbose` as the second arg prints token usage and tool names as they execute.
```bash
python main.py "List files in the working directory and show main.py" --verbose
```

The agent can call the following tools (internals):
- `get_files_info(directory=".")`: list files with sizes
- `get_file_content(file_path)`: read a file (limited by `config.MAX_CHARS`)
- `write_file(file_path, content)`: write/create files within the working dir
- `run_python_file(file_path, args=[])`: run a Python file and capture output

Working directory: all tools operate inside `calculator` (see `call_function.py`). Paths outside are rejected.

### Demo: Calculator CLI
Run the calculator directly:
```bash
python calculator/main.py "3 + 5 * 2"
# => {"expression": "3 + 5 * 2", "result": 13}
```
- Space-delimited tokens are required: e.g., `10 / 2 + 7`
- Supported operators: `+ - * /` with standard precedence

### Quick function tests
Run helper to exercise tools against the `calculator` directory:
```bash
python test_functions.py
```

### Troubleshooting
- Missing key: ensure `.env` has `GEMINI_API_KEY` or export it in your shell
- Path errors: tools only operate inside `calculator`; `..` or absolute paths are blocked
- No output: some scripts print nothing; check captured `STDERR` and return code in results
- Token usage: add `--verbose` as the second CLI arg

### Security model
- Strict path checks keep reads/writes/exec within the working directory
- Parent directories are created only inside the working directory
- Only `.py` files under the working directory can be executed

### License
MIT (or your preferred license)
