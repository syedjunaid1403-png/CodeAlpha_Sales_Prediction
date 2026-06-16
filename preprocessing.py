def preprocess(df):

    if "Unnamed: 0" in df.columns:
        df = df.drop("Unnamed: 0", axis=1)

    X = df[["TV", "Radio", "Newspaper"]]
    y = df["Sales"]

    return X, y