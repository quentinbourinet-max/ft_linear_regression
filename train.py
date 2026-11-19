import csv
import sys
import math


def load_data() -> tuple[list[float], list[float]]:
    mileages: list[float] = []
    prices: list[float] = []
    try:
        with open("data.csv", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            if len(reader.fieldnames) != 2:
                raise ValueError("The file must contain eactly 2 columns")
            for row in reader:
                if None in row:
                    raise ValueError("too many values")
                mileages += [float(row[reader.fieldnames[0]])]
                prices += [float(row[reader.fieldnames[1]])]
                if not math.isfinite(mileages) or not math.isfinite(prices) \
                        or mileages < 0 or prices < 0:
                    raise ValueError("Values must be positive finite numbers")
        return (mileages, prices)
    except (OSError, ValueError, TypeError) as e:
        print(f"{type(e).__name__}: {e}", file=sys.stderr)


def train() -> None:
    mileages, prices = load_data()


if __name__ == "__main__":
    train()
