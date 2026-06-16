import pandas as pd

def load_data():
    df = pd.read_csv(
        "data/advertising.csv",
        sep="\t",
        index_col=0
    )

    return df