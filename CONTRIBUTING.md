# Contributing

Thank you for your interest in contributing to LabDrivers.

Contributions are welcome. Whether you want to fix a bug, improve documentation, add support for a new instrument, or refactor existing code, your help is appreciated.

---

## Development Setup

Clone the repository:

```bash
git clone https://github.com/<your_username>/labdrivers.git

cd labdrivers
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it.

Windows:

```bash
.venv\Scripts\activate
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Install the project in editable mode together with development dependencies:

```bash
pip install -e .[dev]
```

---

## Running Tests

Run all tests:

```bash
pytest
```

Run tests with coverage:

```bash
pytest --cov=labdrivers
```

---

## Code Style

Please follow general Python best practices.

Recommended tools:

- Ruff
- Pytest
- Type hints

---

## Commit Messages

Use short and descriptive commit messages.

Examples:

```
Add support for MS9740B
```

```
Fix spectrum parsing
```

```
Improve VISA timeout handling
```

---

## Pull Requests

Before submitting a pull request, please ensure that:

- all tests pass;
- new functionality includes tests where appropriate;
- documentation is updated if necessary;
- commit history is clean.

---

## Reporting Issues

If you find a bug, please create an Issue and include:

- operating system;
- Python version;
- instrument model;
- connection type;
- error message;
- steps to reproduce.

---

## Feature Requests

Suggestions for new instruments or features are welcome.

Examples:

- support for additional SCPI instruments;
- improved spectrum processing;
- better error handling;
- asynchronous communication.

---

Thank you for helping improve LabDrivers!