
from lambda_function import lambda_handler


def create_event(method, path, body=None):
    return {
        "requestContext": {
            "http": {
                "method": method
            }
        },
        "rawPath": path,
        "body": body
    }


tests = [
    ("GET /health", "GET", "/health", None),

    ("Poprawne dane", "POST", "/predict",
     '{"features": [5.1, 3.5, 1.4, 0.2]}'),

    ("Brak features", "POST", "/predict",
     '{"other": [5.1, 3.5, 1.4, 0.2]}'),

    ("Niepoprawna liczba cech", "POST", "/predict",
     '{"features": [5.1, 3.5, 1.4]}'),

    ("Tekst zamiast liczby", "POST", "/predict",
     '{"features": [5.1, "abc", 1.4, 0.2]}'),

    ("Niepoprawny JSON", "POST", "/predict",
     '{"features": [5.1, 3.5, 1.4,}')
]


for name, method, path, body in tests:
    event = create_event(method, path, body)
    result = lambda_handler(event, None)

    print(name)
    print("Kod HTTP:", result["statusCode"])
    print("Odpowiedź:", result["body"])
    print("-" * 40)
    