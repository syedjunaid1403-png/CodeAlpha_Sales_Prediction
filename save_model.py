import joblib

def save_model(model):

    joblib.dump(
        model,
        "sales_prediction_model.pkl"
    )

    print(
        "\nModel Saved Successfully!"
    )