# SentimentAI

API FastAPI utilisée pour les TP DevOps CI/CD.

## Lancer localement

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn src.main:app --reload
```

## Tester

```bash
pytest tests/ -v --cov=src --cov-report=xml
```

## Docker

```bash
docker build -t sentiment-ai:latest .
docker run -d --name sentiment -p 8080:8000 sentiment-ai:latest
curl http://localhost:8080/health
```
