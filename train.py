import csv
import sys
import math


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


def train() -> None:
    mileages, prices = load_data()
    norm_mileages, mean_mileages, sigma_mileages = normalisation(mileages)


if __name__ == "__main__":
    train()
