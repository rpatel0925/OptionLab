# OptionLab: Options Pricing & Greeks Dashboard
[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://optionlab-5nedgfwc8ynxrkbcjszqmr.streamlit.app/)

Live dashboard: https://optionlab-5nedgfwc8ynxrkbcjszqmr.streamlit.app/

OptionLab is a Python-based options pricing dashboard that implements Black-Scholes valuation, Greeks calculation, implied volatility solving, and payoff visualization.

## Features

- Black-Scholes call and put pricing
- Greeks calculation:
  - Delta
  - Gamma
  - Vega
  - Theta
  - Rho
- Implied volatility solver
- Option payoff diagram
- Scenario table
- Interactive Streamlit dashboard

## Tools Used

- Python
- Streamlit
- NumPy
- SciPy
- pandas
- Matplotlib

## Black-Scholes Model

The Black-Scholes model estimates the theoretical value of a European option using:

```text
S = Current stock price
K = Strike price
T = Time to expiration
r = Risk-free rate
σ = Volatility
