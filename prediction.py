import pandas as pd

def predict_sales(model):

    sample = pd.DataFrame(
        [[230.1, 37.8, 69.2]],
        columns=[
            "TV",
            "Radio",
            "Newspaper"
        ]
    )

    result = model.predict(sample)

    print(
        "\nPredicted Sales:",
        round(result[0], 2)
    )