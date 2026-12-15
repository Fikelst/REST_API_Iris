from predict import predict_iris

test_samples = [
    [5.1, 3.5, 1.4, 0.2],
    [6.0, 2.9, 4.5, 1.5],
    [6.5, 3.0, 5.8, 2.2]
]

for features in test_samples:
    result = predict_iris(features)
    print("Dane:", features)
    print("Przewidziany gatunek:", result)
    print()
