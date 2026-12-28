# PromptLab — Prompt evaluation workspace

## Live demos

- [Railway](https://promptlab-production-bb2b2f34.up.railway.app) — latest independent build succeeded.
- [Render](https://madhu-promptlab-v2.onrender.com) — configured independent service; check build status before use.


Independent portfolio application with original responsive HTML/CSS/JavaScript interface.

## Stack
Python FastAPI · rule-based evaluation · optional model API

## Version 2 features
Saved prompt library, batch test cases, exact/contains/JSON equality, comparison results and JSON export. Model calls require private credentials.

## Design reference
[LangSmith evaluation](https://docs.langchain.com/langsmith/evaluation). Independent academic demo, not copied proprietary code.

## Limitations
No production monitoring, team sync or verified hosted LLM integration. Rule matches are not general model accuracy.

## Run locally
```sh
pip install -r requirements.txt
uvicorn app:app --host 127.0.0.1 --port 8080
```
Open http://localhost:8080; API docs /docs.

Optional model generation requires private server variables LLM_API_KEY, LLM_MODEL, LLM_ACCESS_TOKEN and optional LLM_BASE_URL. Do not commit credentials.

## Deployment
Build Dockerfile at repo root; /health check. See VALIDATION.md.
