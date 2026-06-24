from fastapi.testclient import TestClient

from src.main import app

client = TestClient(app)


def test_health_returns_ok() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_predict_positive_sentiment() -> None:
    response = client.post(
        "/predict",
        json={"text": "Excellent produit, je recommande"},
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["label"] == "POSITIF"
    assert 0 <= payload["score"] <= 1


def test_predict_negative_sentiment() -> None:
    response = client.post(
        "/predict",
        json={"text": "Service lent et mauvais"},
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["label"] == "NEGATIF"
    assert 0 <= payload["score"] <= 1


def test_predict_neutral_sentiment() -> None:
    response = client.post(
        "/predict",
        json={"text": "Le colis est arrive aujourd'hui"},
    )

    assert response.status_code == 200
    assert response.json() == {"label": "NEUTRE", "score": 0.5}


def test_predict_rejects_empty_text() -> None:
    response = client.post("/predict", json={"text": ""})

    assert response.status_code == 422


def test_metrics_endpoint_exposes_sentiment_metrics() -> None:
    client.post("/predict", json={"text": "Excellent produit"})

    response = client.get("/metrics")

    assert response.status_code == 200
    assert "sentiment_predictions_total" in response.text
    assert "sentiment_confidence_score" in response.text
