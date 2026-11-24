*This project has been created as part of the 42 curriculum by qbourine.*

# ft_linear_regression

## Description

ft_linear_regression is an introduction to machine learning: it predicts the
price of a car from its mileage with a linear function trained by gradient
descent, without any library doing the work.

The project is made of two mandatory programs:

- **`train.py`** reads `data.csv`, trains the model and saves `theta0` and
  `theta1` to `thetas.json`.
- **`predict.py`** asks for a mileage and prints the estimated price. Before
  any training, both thetas are 0.

And two bonus programs:

- **`visualize.py`** plots the dataset and the regression line.
- **`precision.py`** measures how well the model fits the dataset.

### How the model works

**Hypothesis**

```
estimatePrice(mileage) = theta0 + theta1 * mileage
```

**Training**

The model minimizes the mean squared error over the `m` cars of the dataset.
At each iteration, both thetas are updated simultaneously with the formulas of
the subject, which are the partial derivatives of that error multiplied by the
learning rate:

```
tmpTheta0 = learningRate * 1/m * sum(estimatePrice(mileage[i]) - price[i])
tmpTheta1 = learningRate * 1/m * sum((estimatePrice(mileage[i]) - price[i]) * mileage[i])

theta0 = theta0 - tmpTheta0
theta1 = theta1 - tmpTheta1
```

**Normalization**

Mileages are around 100 000 km, so the gradient for `theta1` is about
100 000 times larger than the one for `theta0`: no single learning rate works
for both. Mileages are therefore standardized with a z-score before training:

```
x' = (x - mean) / standard_deviation
```

After training, the thetas are converted back to the original scale so that
`predict.py` works with mileages in km:

```
theta1 = theta1' / standard_deviation
theta0 = theta0' - theta1' * mean / standard_deviation
```

On the provided dataset, training gives `theta0 ≈ 8499.60` and
`theta1 ≈ -0.0214`.

### Error handling

- `data.csv`: missing or empty file, wrong number of columns, duplicate
  headers, missing or extra values, non-numeric, negative or non-finite
  values, and files without data are rejected, with the line number.
- Training stops if all mileages are identical (the standard deviation would
  be 0), if values are too large to be computed, or if the resulting thetas
  are not finite.
- `predict.py` falls back to `theta0 = theta1 = 0` if `thetas.json` is missing
  or invalid, and rejects negative or non-numeric mileages.

### Precision (bonus)

| Metric | Meaning | Value on `data.csv` |
|---|---|---|
| MAE | average error, in € | 557.84 € |
| RMSE | average error, larger errors weigh more | 667.57 € |
| R² | share of the price variation explained by the mileage (1 is perfect, 0 is no better than always predicting the mean price) | 0.7330 |

## Instructions

### Requirements

- Linux
- [uv](https://docs.astral.sh/uv/getting-started/installation/), which also
  installs the right Python version (3.10) and matplotlib in a local virtual
  environment

### Usage

```sh
make            # create the virtual environment and install dependencies
make train      # train the model and write thetas.json
make predict    # estimate the price of a car for a given mileage
make visualize  # plot the data and the regression line (also saved to plot.png)
make precision  # print MAE, RMSE and R²
make clean      # remove thetas.json, plot.png and __pycache__
make fclean     # clean, and remove the virtual environment
make re         # fclean, then reinstall
```

The dataset must be a `data.csv` file in the project root, with a header and
two columns: mileage (km) and price.

## Resources

### References

- [Google Machine Learning Crash Course – Linear regression](https://developers.google.com/machine-learning/crash-course/linear-regression)
- [Google Machine Learning Crash Course – Gradient descent](https://developers.google.com/machine-learning/crash-course/linear-regression/gradient-descent)
- [Google Machine Learning Crash Course – Normalization](https://developers.google.com/machine-learning/crash-course/numerical-data/normalization)
- [DataCamp – Normalization vs standardization](https://www.datacamp.com/tutorial/normalization-vs-standardization)
- [Wikipedia – Feature scaling](https://en.wikipedia.org/wiki/Feature_scaling)
- [Exo7 – Descente de gradient (PDF, French)](https://exo7math.github.io/deepmath-exo7/descente/descente.pdf)
- [maths-et-tiques – Least squares fitting (PDF, French)](https://maths-et-tiques.fr/telech/19StatTM.pdf)
- [matplotlib documentation](https://matplotlib.org/stable/)
- [uv documentation](https://docs.astral.sh/uv/)

### Use of AI

An AI assistant (Claude) was used as a reviewer and tutor, not to write the
programs:

- **Code review**: it ran the code on edge cases (malformed CSV files, huge
  values, identical mileages or prices) and pointed out bugs and missing
  checks. All Python code (`train.py`, `predict.py`, `visualize.py`,
  `precision.py`) was written by hand.
- **Explanations**: the mathematics behind the gradient descent formulas,
  least squares, z-score normalization and the precision metrics, and
  pointers to the references above.
- **Generated files**: the `Makefile` and this `README.md` were written by
  the AI at my request, then reviewed.
