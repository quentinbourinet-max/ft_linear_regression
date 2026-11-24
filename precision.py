from train import load_data, estimate_price
from predict import load_thetas


def calc_mae(mileages: list[float], prices: list[float],
             theta0: float, theta1: float) -> float:
    errors: list[float] = []
    for mileage, price in zip(mileages, prices):
        err = estimate_price(theta0, theta1, mileage) - price
        errors += [abs(err)]
    mae = sum(errors) / len(errors)
    return mae


def calc_rmse(mileages: list[float], prices: list[float],
              theta0: float, theta1: float) -> float:
    errors: list[float] = []
    for mileage, price in zip(mileages, prices):
        err = estimate_price(theta0, theta1, mileage) - price
        errors += [err * err]
    rmse = (sum(errors) / len(errors)) ** 0.5
    return rmse


def calc_coef(mileages: list[float], prices: list[float],
              theta0: float, theta1: float) -> float | None:
    ss_res: list[float] = []
    ss_tot: list[float] = []
    mean_prices = sum(prices) / len(prices)
    for mileage, price in zip(mileages, prices):
        err = estimate_price(theta0, theta1, mileage) - price
        dif_price = price - mean_prices
        ss_tot += [dif_price * dif_price]
        ss_res += [err * err]
    if sum(ss_tot) == 0:
        return None
    r_sqrd = 1 - (sum(ss_res) / sum(ss_tot))
    return r_sqrd


def precisions() -> tuple[float, float, float | None]:
    theta0, theta1 = load_thetas()
    mileages, prices = load_data()
    mae = calc_mae(mileages, prices, theta0, theta1)
    rmse = calc_rmse(mileages, prices, theta0, theta1)
    r_sqrd = calc_coef(mileages, prices, theta0, theta1)
    return (mae, rmse, r_sqrd)


if __name__ == "__main__":
    mae, rmse, r_sqrd = precisions()
    print(f"MAE (Mean Absolute Error): {mae:.2f} €")
    print(f"RMSE (Root Mean Squared Error): {rmse:.2f} €")
    if r_sqrd is not None:
        print(f"R² (Coefficient of Determination): {r_sqrd:.4f}")
    else:
        print("R² undefined: all prices are identical")
