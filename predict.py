import json
import math
import sys


def read_mileage() -> None | float:
    try:
        kilom = float(input("Enter mileage in kilometers : "))
        if kilom < 0 or not math.isfinite(kilom):
            raise ValueError
        return kilom
    except ValueError:
        print("Error: mileage must be a positive number", file=sys.stderr)
        return None
    except EOFError:
        print("\nNo input, end of the program", file=sys.stderr)
        return None
    except KeyboardInterrupt:
        print("\nKeyboardInterrupt: end of the program", file=sys.stderr)
        return None


def load_thetas() -> tuple[float, float]:
    try:
        with open("thetas.json", "r", encoding="utf-8") as thetas:
            data = json.load(thetas)
            theta0 = float(data["theta0"])
            theta1 = float(data["theta1"])
            if isinstance(data["theta0"], bool) or isinstance(data["theta1"],
                                                              bool):
                raise ValueError("Thetas can't be a boolean")
            if not math.isfinite(theta0) or not math.isfinite(theta1):
                raise ValueError("Thetas must be finite numbers")
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f"Warning: could not load thetas.json ({type(e).__name__}: {e}),"
              " using theta0 = theta1 = 0", file=sys.stderr)
        theta0 = float(0)
        theta1 = float(0)
    return (theta0, theta1)


def estimate() -> None | float:
    kilom = read_mileage()
    if kilom is None:
        return None
    theta0, theta1 = load_thetas()
    res = theta0 + (theta1 * kilom)
    if not math.isfinite(res):
        print("Error: estimated price is too large to be computed",
              file=sys.stderr)
        return None
    if res < 0:
        res = float(0)
        print("mileage beyond model range, price clamped to 0 ",
              file=sys.stderr)
    return res


if __name__ == "__main__":
    price = estimate()
    if price is None:
        sys.exit(1)
    print(f"Estimated price : {price:.2f} euro")
