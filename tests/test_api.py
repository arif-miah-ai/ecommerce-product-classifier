
from fastapi.testclient import TestClient

from api.main import app


client = TestClient(app)


# =====================================
# TEST HOME ENDPOINT
# =====================================

def test_home():

    response = client.get("/")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "running"


# =====================================
# TEST HEALTH ENDPOINT
# =====================================

def test_health():

    response = client.get("/health")

    assert response.status_code == 200

    assert response.json()["status"] == "healthy"


# =====================================
# TEST SINGLE PREDICTION
# =====================================

def test_single_prediction():

    response = client.post(
        "/predict",
        json={
            "text": "Samsung Galaxy smartphone with 128GB storage"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["predicted_category"] == "Electronics"


# =====================================
# TEST BATCH PREDICTION
# =====================================

def test_batch_prediction():

    response = client.post(
        "/predict/batch",
        json={
            "texts": [
                "Samsung Galaxy smartphone with 128GB storage",
                "Python programming book",
                "Men cotton t-shirt",
                "Wooden dining table"
            ]
        }
    )

    assert response.status_code == 200

    data = response.json()

    predictions = data["predictions"]

    assert len(predictions) == 4

    assert predictions[0]["predicted_category"] == "Electronics"

    assert predictions[1]["predicted_category"] == "Books"

    assert predictions[2]["predicted_category"] == "Clothing & Accessories"

    assert predictions[3]["predicted_category"] == "Household"


# =====================================
# TEST INVALID SINGLE INPUT
# =====================================

def test_invalid_single_prediction():

    response = client.post(
        "/predict",
        json={
            "text": "   "
        }
    )

    assert response.status_code == 422


# =====================================
# TEST EMPTY BATCH INPUT
# =====================================

def test_empty_batch():

    response = client.post(
        "/predict/batch",
        json={
            "texts": []
        }
    )

    assert response.status_code == 422
