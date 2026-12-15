import json
import math

from predict import predict_iris


def response(status_code, body):
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps(body)
    }


def lambda_handler(event, context):

    method = event.get("requestContext", {}).get("http", {}).get("method")
    path = event.get("rawPath", "")

    if method == "GET" and path == "/health":
        return response(200, {
            "status": "ok"
        })

    if method == "POST" and path == "/predict":

        try:
            body = json.loads(event.get("body") or "")
        except (json.JSONDecodeError, TypeError):
            return response(400, {
                "error": "Niepoprawny JSON"
            })

        if not isinstance(body, dict) or "features" not in body:
            return response(400, {
                "error": "Brak pola features"
            })

        features = body["features"]

        if not isinstance(features, list) or len(features) != 4:
            return response(400, {
                "error": "Pole features musi zawierać dokładnie 4 wartości"
            })

        if any(
            isinstance(value, bool)
            or not isinstance(value, (int, float))
            or not math.isfinite(value)
            for value in features
        ):
            return response(400, {
                "error": "Wszystkie cechy muszą być poprawnymi liczbami"
            })

        prediction = predict_iris(features)

        return response(200, {
            "prediction": prediction
        })

    return response(404, {
        "error": "Nie znaleziono endpointu"
    })
