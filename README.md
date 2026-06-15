# BankBot Agent (Local)

Architecture diagram (simple):

```mermaid
flowchart TD
  Start --> MainAgent
  MainAgent -->|ACTION| Tools
  MainAgent -->|HANDOFF| LoanAgent
  Tools --> MainAgent
  LoanAgent -->|HANDOFF| MainAgent
  LoanAgent -->|END| End
```

Folder explanation:
- `app.py`: CLI entrypoint.
- `config/`: environment settings.
- `llm/`: Ollama LLM factory.
- `prompts/`: agent prompt templates.
- `agents/`: agent implementations.
- `tools/`: LangChain tools wrapping utility functions.
- `rag/`: vector DB and ingestion utilities.
- `graph/`: LangGraph workflow builder.
- `data/`: source CSVs (BankFAQs.csv, vietnam_bank_branches.csv).

Ollama installation:

1. Install Ollama locally (follow Ollama docs): https://ollama.ai
2. Download or run a local model such as `qwen2.5:7b`.

ChromaDB ingestion:

Run the ingest script to populate the vector DB:

```bash
python rag/ingest.py
```

Running the chatbot:

1. Copy `.env.example` to `.env` and set `OLLAMA_MODEL` if needed.
2. Install requirements: `pip install -r requirements.txt`.
3. Run: `python app.py`.

Adding new tools:

1. Create a module in `tools/` that exposes a `make_*_tool()` function returning a `Tool`.
2. Register the tool in `agents/main_agent.py` or `agents/loan_agent.py`.

Adding new agents:

1. Subclass `BaseAgent` in `agents/`.
2. Provide prompt file in `prompts/` and register tools.
# BankBot Agent\nStarter project structure.