import joblib

model = joblib.load("iris_model.joblib")

class_names = [
    "setosa",
    "versicolor",
    "virginica"
]


def predict_iris(features):

    prediction = model.predict([features])

    predicted_class = class_names[prediction[0]]

    return predicted_class
