# WSS

## Development Setup

WSS uses a Python `src` layout:

```text
WSS/
├── src/
│   └── wss/
│       ├── __init__.py
│       ├── brain.py
│       ├── cell.py
│       ├── game.py
│       └── ...
├── tests/
│   └── test_cell.py
├── pyproject.toml
└── README.md
```

Because the Python package is located under `src/`, the project should be installed in editable mode rather than running test files directly from the `tests` directory.

## Requirements

- Python 3.12+
- `python3-venv`
- `pip`

## Create the Virtual Environment

From the project root:

```bash
cd ./WSS
python3 -m venv .venv
```

This creates a local virtual environment:

```text
WSS/
├── .venv/
├── src/
├── tests/
└── ...
```

The `.venv` directory should not be committed to Git.

## Activate the Virtual Environment
```bash
source .venv/bin/activate
```

Your terminal prompt should now look similar to:

```text
(.venv) abc@container:~/workspace/WSS$
```
## Install WSS

With the virtual environment activated:

```bash
pip install -e .
```

The `-e` option installs WSS in **editable mode**. This means changes made to files under `src/wss/` are immediately available without reinstalling the package.

For example:

```python
from wss.cell import Cell
```

will work from tests and other Python modules.

## Running Tests

Run commands from the project root:

```bash
cd ./WSS
```

### Run a specific test file

```bash
python tests/test_cell.py
```

## Typical Development Workflow

After cloning the repository:

```bash
cd ./WSS

python3 -m venv .venv

source .venv/bin/activate
pip install -e .
```

For future sessions:

```bash
cd ~/workspace/WSS
source .venv/bin/activate
```

Then development can be performed normally:
```bash
python tests/test_cell.py
```