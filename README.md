# REST API dla modelu AI w AWS – Iris

## 1. Opis projektu

Projekt polega na udostępnieniu modelu uczenia maszynowego poprzez REST API z wykorzystaniem usług Amazon Web Services (AWS).

Model został przygotowany do klasyfikacji kwiatów irysa na podstawie czterech cech:
- długości działki kielicha (sepal length),
- szerokości działki kielicha (sepal width),
- długości płatka (petal length),
- szerokości płatka (petal width).

System przewiduje jeden z trzech gatunków:
- setosa,
- versicolor,
- virginica.

## 2. Wykorzystane technologie

- **Python 3.12** – język programowania wykorzystany do przygotowania modelu i funkcji Lambda.
- **Scikit-learn** – biblioteka wykorzystana do utworzenia modelu klasyfikacyjnego.
- **NumPy i SciPy** – biblioteki wykorzystywane przez środowisko uczenia maszynowego.
- **Joblib** – zapis i odczyt wytrenowanego modelu.
- **AWS Lambda** – uruchamianie kodu obsługującego żądania API.
- **Amazon API Gateway (HTTP API)** – udostępnienie modelu poprzez publiczne endpointy REST API.
- **Amazon S3** – przechowywanie paczki wdrożeniowej wykorzystanej do aktualizacji funkcji Lambda.

## 3. Architektura systemu

System składa się z dwóch głównych usług AWS:

- **Amazon API Gateway** – odbiera żądania HTTP od klienta i przekazuje je do funkcji Lambda.
- **AWS Lambda** – obsługuje żądanie, sprawdza poprawność danych i wykonuje predykcję przy użyciu wytrenowanego modelu.

Model Iris jest zapisany w pliku `iris_model.joblib` i wykorzystywany przez funkcję Lambda.

Przepływ danych wygląda następująco:

1. Klient wysyła żądanie HTTP do API Gateway.
2. API Gateway przekazuje żądanie do funkcji Lambda.
3. Lambda sprawdza poprawność otrzymanych danych.
4. W przypadku poprawnych danych wykonywana jest predykcja przy użyciu modelu Iris.
5. Wynik lub komunikat błędu zostaje zwrócony klientowi w formacie JSON.

## 4. Endpointy API

**Adres bazowy API:**

`https://t56f14hz2i.execute-api.eu-north-1.amazonaws.com`

### GET /health

Sprawdza dostępność API.

Przykładowa odpowiedź:

```json
{
  "status": "ok"
}
```

Kod odpowiedzi: `200 OK`.

### POST /predict

Przyjmuje cztery wartości opisujące kwiat irysa i zwraca przewidywany gatunek.

Przykładowe żądanie:

```json
{
  "features": [5.1, 3.5, 1.4, 0.2]
}
```

Przykładowa odpowiedź:

```json
{
  "prediction": "setosa"
}
```

Wymagane jest przekazanie dokładnie czterech wartości liczbowych w polu `features`.

## 5. Walidacja i obsługa błędów

API sprawdza poprawność otrzymanych danych przed wykonaniem predykcji.

Obsługiwane przypadki błędów:

| Sytuacja | Kod HTTP | Komunikat |
|---|---:|---|
| Brak pola `features` | 400 | Brak pola features |
| Nieprawidłowa liczba cech | 400 | Pole features musi zawierać dokładnie 4 wartości |
| Tekst zamiast liczby | 400 | Wszystkie cechy muszą być poprawnymi liczbami |
| Niepoprawny JSON | 400 | Niepoprawny JSON |
| Nieznany endpoint | 404 | Nie znaleziono endpointu |

Walidacja zapobiega przekazaniu do modelu danych o nieprawidłowym formacie.

## 6. Przykładowe testy

Do testowania API można wykorzystać terminal i polecenie `curl`.

Przykład testu predykcji:

```bash
curl -X POST "https://t56f14hz2i.execute-api.eu-north-1.amazonaws.com/predict" \
  -H "Content-Type: application/json" \
  -d '{"features":[5.1,3.5,1.4,0.2]}'
```

Oczekiwana odpowiedź:

```json
{
  "prediction": "setosa"
}
```

W projekcie sprawdzono również:
- dostępność endpointu `/health`,
- predykcje dla trzech różnych gatunków irysa,
- brak wymaganego pola `features`,
- nieprawidłową liczbę cech,
- tekst zamiast wartości liczbowej,
- niepoprawny format JSON.

Testy lokalne oraz testy wdrożonego API zakończyły się oczekiwanymi odpowiedziami.

## 7. Struktura projektu

Projekt zawiera następujące pliki i katalogi:

- `train_model.py` – przygotowanie i trenowanie modelu klasyfikacyjnego.
- `predict.py` – wczytanie modelu i wykonanie predykcji.
- `lambda_function.py` – obsługa żądań API w AWS Lambda.
- `test_predict.py` – testowanie samej funkcji predykcyjnej.
- `test_lambda.py` – testowanie funkcji Lambda i walidacji danych.
- `iris_model.joblib` – zapisany, wytrenowany model.
- `lambda_package/` – biblioteki i zależności potrzebne do uruchomienia modelu w AWS Lambda.
- `lambda_deployment.zip` – paczka wdrożeniowa funkcji Lambda.
- `README.md` – dokumentacja projektu.

## 8. Wdrożenie w AWS

Do uruchomienia projektu wykorzystano usługi AWS Lambda oraz Amazon API Gateway (HTTP API).

### Konfiguracja AWS Lambda

1. Utworzono funkcję Lambda o nazwie `iris-prediction-api` w języku Python 3.12.
2. Ustawiono architekturę x86_64.
3. Przygotowano paczkę wdrożeniową zawierającą kod projektu oraz wymagane biblioteki.
4. Paczkę wdrożeniową przesłano do Amazon S3.
5. Wykorzystano paczkę z S3 do aktualizacji kodu funkcji Lambda.

### Konfiguracja API Gateway

1. Utworzono API typu HTTP API.
2. Dodano integrację z funkcją AWS Lambda.
3. Skonfigurowano trasę `GET /health`.
4. Skonfigurowano trasę `POST /predict`.
5. Ustawiono etap `$default` z automatycznym wdrażaniem zmian.

### Adres wdrożonego API

`https://t56f14hz2i.execute-api.eu-north-1.amazonaws.com`

## 9. Wersje środowiska i bibliotek

Projekt został przygotowany z wykorzystaniem następujących wersji:

- Python 3.12.3 – lokalne środowisko WSL.
- Python 3.12 – środowisko AWS Lambda.
- scikit-learn 1.10.0.
- NumPy 2.5.5.
- SciPy 1.18.1.
- Joblib 1.6.0.

## 10. Diagram architektury

```mermaid
flowchart TD
    A["Klient<br/>Żądanie HTTP"] --> B["Amazon API Gateway<br/>HTTP API"]
    B --> C["AWS Lambda<br/>Obsługa żądania i walidacja danych"]
    C --> D["Model Iris<br/>iris_model.joblib"]
    D --> C
    C --> B
    B --> A
```

## 11. Uruchomienie i testowanie

### Testowanie wdrożonego API

API jest dostępne pod adresem:

`https://t56f14hz2i.execute-api.eu-north-1.amazonaws.com`

Sprawdzenie dostępności:

```bash
curl https://t56f14hz2i.execute-api.eu-north-1.amazonaws.com/health
```

Przykładowa odpowiedź:

```json
{
  "status": "ok"
}
```

### Test predykcji

Przykładowe żądanie:

```bash
curl -X POST "https://t56f14hz2i.execute-api.eu-north-1.amazonaws.com/predict" \
  -H "Content-Type: application/json" \
  -d '{"features":[5.1,3.5,1.4,0.2]}'
```

Oczekiwana odpowiedź:

```json
{
  "prediction": "setosa"
}
```

### Uruchomienie testów lokalnych

Testy można wykonać w środowisku Python, korzystając z poleceń:

```bash
python test_predict.py
python test_lambda.py
```

Testy sprawdzają poprawność predykcji, działanie obsługi żądań oraz walidację nieprawidłowych danych.

## 12. Bezpieczeństwo i koszty

- Funkcja Lambda korzysta z dedykowanej roli IAM o nazwie `IrisLambdaExecutionRole`.
- Do roli przypisano politykę `AWSLambdaBasicExecutionRole`, która umożliwia funkcji zapisywanie logów w Amazon CloudWatch.
- Dane dostępowe i sekrety nie są przechowywane bezpośrednio w kodzie.
- W projekcie wykorzystano usługi AWS, których koszty zależą od wykorzystania zasobów i dostępnych limitów bezpłatnego planu lub kredytów.
- Po zakończeniu prezentacji zasoby AWS można usunąć, aby uniknąć dalszych kosztów.