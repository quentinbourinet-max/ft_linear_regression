from train import load_data, estimate_price
from predict import load_thetas
import matplotlib.pyplot as plt


def draw_graph() -> None:
    mileages, prices = load_data()
    theta0, theta1 = load_thetas()
    plt.xlabel("mileages (in km)")
    plt.ylabel("prices (in €)")
    plt.title("Price of a car as a function of its mileage")
    plt.scatter(x=mileages, y=prices, marker="x", c="blue", label="data")
    plt.plot(
       [min(mileages), max(mileages)],
       [estimate_price(theta0, theta1, min(mileages)),
        estimate_price(theta0, theta1, max(mileages))],
       color="red",
       label=f"price = {theta1:.4f} x mileage + {theta0:.2f}"
    )
    plt.legend()
    plt.savefig("plot.png")
    plt.show()


if __name__ == "__main__":
    draw_graph()
