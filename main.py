from data_loader import load_data
from preprocessing import preprocess
from visualization import visualize
from model import train_model
from evaluation import evaluate
from prediction import predict_sales
from save_model import save_model

from sklearn.model_selection import train_test_split

def main():

    print("Loading Dataset...")

    df = load_data()

    print(df.columns)
    print(df.head())

    visualize(df)

    X, y = preprocess(df)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    model = train_model(
        X_train,
        y_train
    )

    evaluate(
        model,
        X_test,
        y_test
    )

    predict_sales(model)

    save_model(model)

if __name__ == "__main__":
    main()