import json
import math


def main() -> None | float:
    try:
        kilom = float(input("enter mileage in kilometers : "))
        if kilom < 0 or not math.isfinite(kilom):
            raise ValueError("Mileage can't be negative, nan or inf")
    except ValueError as e:
        print(e)
        return None
    except EOFError as e:
        print(e)
        return None
    except KeyboardInterrupt:
        print("KeyboardInterrupt: end of the program")
        return None
    with open("thetas.json", "r", encoding="utf-8") as thetas:
        data = json.load(thetas)
        theta0 = float(data["theta0"])
        theta1 = float(data["theta1"])
        res = theta0 + (theta1 * kilom)
    return res


if __name__ == "__main__":
    price = main()
    if price is not None:
        print(f"Estimated price : {price:.2f} euro")
