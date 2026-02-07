# Multi-Agent Deep Document Intelligence

A multi-agent AI system for processing long, unstructured documents using LangGraph and Google Gemini.

## Features
- **Context-Aware Summary Agent**: Generates concise summaries.
- **Action & Dependency Extraction Agent**: Identifies tasks, owners, and dependencies.
- **Risk & Open-Issues Agent**: Detects risks and open questions.
- **Orchestration**: Parallel execution and result aggregation via LangGraph.

## Prerequisities
- Python 3.9+
- Google Cloud Project with Gemini API enabled
- `GOOGLE_API_KEY` environment variable

## Installation
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set up environment variables:
   Copy `.env.example` to `.env` and add your API key:
   ```env
   GOOGLE_API_KEY=your_key_here
   ```

## Usage
Run the main script with a document path:
```bash
python main.py sample.txt
```

## Structure
- `agents/`: Agent implementations.
- `schemas.py`: Data models.
- `graph.py`: LangGraph orchestration.
- `main.py`: Entry point.
