from sklearn.metrics import r2_score
from sklearn.metrics import mean_squared_error

def evaluate(model, X_test, y_test):

    predictions = model.predict(X_test)

    print("\nR2 Score:")
    print(r2_score(y_test, predictions))

    print("\nMean Squared Error:")
    print(mean_squared_error(
        y_test,
        predictions
    ))