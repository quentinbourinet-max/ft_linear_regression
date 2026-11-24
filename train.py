import csv
import sys
import math
import json


def load_data() -> tuple[list[float], list[float]]:
    mileages: list[float] = []
    prices: list[float] = []
    try:
        with open("data.csv", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames is None:
                raise ValueError("File is empty")
            if len(reader.fieldnames) != 2:
                raise ValueError("The file must contain exactly 2 columns")
            if reader.fieldnames[0] == reader.fieldnames[1]:
                raise ValueError("The title of both columns must be different")
            for row in reader:
                if None in row:
                    raise ValueError("Too many values at"
                                     f" line {reader.line_num}")
                if None in row.values():
                    raise ValueError("Missing value at line "
                                     f"{reader.line_num}")
                try:
                    mileage = float(row[reader.fieldnames[0]])
                    price = float(row[reader.fieldnames[1]])
                except ValueError as e:
                    raise ValueError(f"{e} at line {reader.line_num}")
                if not math.isfinite(price)\
                        or not math.isfinite(mileage)\
                        or mileage < 0 or\
                        price < 0:
                    raise ValueError("Values must be positive finite numbers,"
                                     f" check line {reader.line_num}")
                mileages += [mileage]
                prices += [price]
            if len(mileages) == 0:
                raise ValueError("No data in file")
        return (mileages, prices)
    except (OSError, ValueError, csv.Error) as e:
        print(f"{type(e).__name__}: {e}", file=sys.stderr)
        sys.exit(1)


def average_mileage(mileages: list[float]) -> float:
    mean = math.fsum(mileages) / len(mileages)
    return mean


def standard_deviation(mileages: list[float], mean_mileages: float) -> float:
    sqrd_deviations: list[float] = []
    for mileage in mileages:
        sqrd_deviations += [((mileage - mean_mileages) ** 2)]
    sigma = (math.fsum(sqrd_deviations) / len(mileages)) ** 0.5
    return sigma


def normalisation(mileages: list[float]) -> tuple[list[float], float, float]:
    if max(mileages) == min(mileages):
        print("ValueError: all mileages are identical, at least 2 different"
              " values are needed",
              file=sys.stderr)
        sys.exit(1)
    mean_mileages = average_mileage(mileages)
    sigma_mileages = standard_deviation(mileages, mean_mileages)
    norm_mileages: list[float] = []
    for mileage in mileages:
        norm_mileages += [(mileage - mean_mileages) / sigma_mileages]
    return (norm_mileages, mean_mileages, sigma_mileages)


def estimate_price(theta0: float, theta1: float, mileage: float) -> float:
    price = theta0 + (theta1 * mileage)
    return price


def grad_calc(norm_mileages: list[float],
              prices: list[float]) -> tuple[float, float]:
    m = len(prices)
    theta0, theta1 = 0, 0
    learning_rate = 0.1
    iterations = 1000
    for _ in range(iterations):
        errors: float = 0
        mileages_errors: float = 0
        for mileage, price in zip(norm_mileages, prices):
            err = estimate_price(theta0, theta1, mileage) - price
            errors += err
            mileages_errors += err * mileage
        tmp0 = learning_rate * errors / m
        tmp1 = learning_rate * mileages_errors / m
        theta0 -= tmp0
        theta1 -= tmp1
    return (theta0, theta1)


def denormalisation(theta0: float, theta1: float, mean_mileages: float,
                    sigma_mileages: float) -> tuple[float, float]:
    t1 = theta1 / sigma_mileages
    t0 = theta0 - (theta1 * mean_mileages / sigma_mileages)
    return (t0, t1)


def create_save(theta0: float, theta1: float) -> None:
    thetas = {
        "theta0": theta0,
        "theta1": theta1
    }
    if not math.isfinite(theta0) or not math.isfinite(theta1):
        print("ValueError: Calculated theta isn't a finite value",
              file=sys.stderr)
        sys.exit(1)
    try:
        with open("thetas.json", "w", encoding="utf-8") as f:
            json.dump(thetas, f)
    except OSError as e:
        print(f"{type(e).__name__}: could not save thetas", file=sys.stderr)
        sys.exit(1)


def train() -> None:
    mileages, prices = load_data()
    try:
        norm_mileages, mean_mileages, sigma_mileages = normalisation(mileages)
        theta0, theta1 = grad_calc(norm_mileages, prices)
        theta0, theta1 = denormalisation(theta0, theta1, mean_mileages,
                                         sigma_mileages)
    except OverflowError as e:
        print(f"{type(e).__name__}: Values are too large to be computed",
              file=sys.stderr)
        sys.exit(1)
    create_save(theta0, theta1)


if __name__ == "__main__":
    train()
    print("Training complete.")
