# Derivatives Pricer and Hedger
This project focuses on calculating the price of certain derivatives given a dataset of synthetic data. Then, it will calculate the relevant payoffs, greeks and relative metrics.


## Current implementation

### Pricing
- Black–Scholes European call and put options.

### Greeks
- Delta: sensitivity of the option price to the underlying asset price.

## Model assumptions

The initial Black–Scholes implementation assumes:

- European-style options (exercise only at maturity).
- Constant risk-free interest rate.
- Constant volatility.
- No dividends.
- A frictionless market.

## Technologies

- Python 3.11
- NumPy
- SciPy
- pytest

## Running the tests

Activate the Conda environment:

```bash
conda activate derivatives_pricer
```

Run the test suite from the project root:

```bash
pytest -v
```

## Project structure

```text
derivatives_pricer/
├── data/
├── notebooks/
├── results/
├── src/
│   ├── analytics/
│   ├── data/
│   ├── engines/
│   │   └── black_scholes.py
│   ├── greeks/
│   │   └── black_scholes_greeks.py
│   └── models/
├── tests/
│   ├── test_black_scholes.py
│   └── test_greeks.py
├── .gitignore
├── pytest.ini
└── README.md
```

## Scope
The project is intended as a practical implementation of derivatives pricing concepts, with an emphasis on readable code, mathematical correctness, and automated testing.
