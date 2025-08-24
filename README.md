# Tool-Using AI Agent

A robust AI agent that uses various tools (calculator, weather, knowledge base, currency conversion) to answer questions.

## Features

- Mathematical calculations
- Temperature lookup for major cities
- Knowledge base queries
- Currency conversion
- Error handling and logging
- Extensible tool system

## Installation

1. Clone this repository
2. No additional dependencies required (uses standard library only)

## Usage

Run the agent with:

```bash
python main.py "your question here"

## Quick Start

### Python 3.10+ recommended

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### Run

```bash
python main.py "What is 12.5% of 243?"
python main.py "Summarize today's weather in Paris in 3 words"
python main.py "Who is Ada Lovelace?"
python main.py "Add 10 to the average temperature in Paris and London right now."
```

### Test
```bash 
python -m pytest tests/test_smoke.py  -v
```
