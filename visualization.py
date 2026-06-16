import matplotlib.pyplot as plt

def visualize(df):

    plt.figure(figsize=(8,5))

    plt.scatter(
        df["TV"],
        df["Sales"]
    )

    plt.xlabel("TV Advertising")
    plt.ylabel("Sales")

    plt.title("TV Ads vs Sales")

    plt.show()