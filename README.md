# SentimentAI

API FastAPI utilisee pour les TP DevOps CI/CD.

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

## TP4 - Terraform

Terraform decrit l'environnement staging Docker dans `infra/`.

```bash
cd infra
terraform init
terraform validate
terraform plan
terraform apply -auto-approve
terraform output app_url
```

L'application staging est exposee par defaut sur `http://localhost:8001`.

## TP5 - Monitoring

L'API expose les metriques Prometheus sur `/metrics`.

```bash
cd monitoring
docker compose up -d
```

Services:

- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000
- SentimentAI metrics: http://localhost:8001/metrics
