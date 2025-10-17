# 🧪 Artificial Pancreas System (APS) Prototype

This is a simplified, data-driven Python prototype of an Artificial Pancreas System (APS) class, designed to regulate simulated blood glucose levels based on external events (meals and exercise).

---

## 🚀 Setup and Installation

This project requires **Python 3** and uses **pytest** for running tests.

### 1. Create a Virtual Environment (Venv)

It is highly recommended to use a virtual environment to manage dependencies.

| Operating System | Chained Setup Command |
|-----------------|----------------------|
| Linux / macOS (Bash/Zsh) | `python3 -m venv .venv && source .venv/bin/activate` |
| Windows (CMD) | `python -m venv .venv & .venv\Scripts\activate` |
| Windows (PowerShell) | `python -m venv .venv; & .venv\Scripts\activate` |

### 2. Install Dependencies

With the virtual environment activated, install the necessary libraries:

```bash
pip install -r requirements.txt
```

---

## 💻 Running Tests

The core functionality of the `ArtificialPancreasSystem` class is validated using pytest.

### 1. Activate the Venv

If your environment is not already active, use the command appropriate for your system:

| Operating System | Activation Command |
|-----------------|-------------------|
| Linux / macOS (Bash/Zsh) | `source .venv/bin/activate` |
| Windows (CMD/PowerShell) | `.\.venv\Scripts\activate` |

### 2. Run Pytest

Execute all tests from the root directory:

```bash
pytest tests/test_artificial_pancreas.py -v -s
```

### 3. Deactivate

When you are finished working on the project, deactivate the environment:

```bash
deactivate
```

---

## 📋 Quick Reference

### Complete Workflow

```bash
# Setup (one-time)
python3 -m venv .venv
source .venv/bin/activate  # or appropriate command for your OS
pip install -r requirements.txt

# Testing (each session)
source .venv/bin/activate  # or appropriate command for your OS
pytest tests/test_artificial_pancreas.py -v -s
deactivate
```

---