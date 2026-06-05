import matplotlib.colors as colors
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from option_pricing import (
    black_scholes_price,
    calculate_greeks,
    implied_volatility,
    option_payoff,
)


st.set_page_config(
    page_title="OptionLab",
    layout="wide"
)


st.title("OptionLab: Options Pricing & Greeks Dashboard")

st.write(
    """
    OptionLab is a Python-based options pricing dashboard that implements
    Black-Scholes valuation, Greeks calculation, implied volatility solving,
    and payoff visualization.
    """
)


st.sidebar.header("Option Inputs")

option_type = st.sidebar.selectbox("Option Type", ["call", "put"])

S = st.sidebar.number_input("Stock Price", min_value=1.0, value=100.0, step=1.0)
K = st.sidebar.number_input("Strike Price", min_value=1.0, value=100.0, step=1.0)
T_days = st.sidebar.number_input("Days to Expiration", min_value=1, value=30, step=1)
r_percent = st.sidebar.number_input("Risk-Free Rate (%)", min_value=0.0, value=5.0, step=0.25)
sigma_percent = st.sidebar.number_input("Volatility (%)", min_value=0.1, value=25.0, step=1.0)

T = T_days / 365
r = r_percent / 100
sigma = sigma_percent / 100


price = black_scholes_price(S, K, T, r, sigma, option_type)
greeks = calculate_greeks(S, K, T, r, sigma, option_type)


st.header("Black-Scholes Price")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Option Type", option_type.upper())
col2.metric("Theoretical Price", f"${price:.2f}")
col3.metric("Stock Price", f"${S:.2f}")
col4.metric("Strike Price", f"${K:.2f}")


st.header("Greeks")

g1, g2, g3, g4, g5 = st.columns(5)

g1.metric("Delta", f"{greeks['Delta']:.4f}")
g2.metric("Gamma", f"{greeks['Gamma']:.4f}")
g3.metric("Vega", f"{greeks['Vega']:.4f}")
g4.metric("Theta", f"{greeks['Theta']:.4f}")
g5.metric("Rho", f"{greeks['Rho']:.4f}")


st.header("Implied Volatility Solver")

market_price = st.number_input(
    "Observed Market Option Price",
    min_value=0.01,
    value=max(0.01, float(price)),
    step=0.25,
)

iv = implied_volatility(market_price, S, K, T, r, option_type)

if iv is not None:
    st.success(f"Implied Volatility: {iv:.2%}")
else:
    st.warning("Could not solve implied volatility for these inputs.")


st.header("Payoff Diagram")

stock_range = np.linspace(S * 0.5, S * 1.5, 100)
payoff = option_payoff(stock_range, K, price, option_type)

fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(stock_range, payoff, label=f"{option_type.upper()} Payoff")
ax.axhline(0, linestyle="--")
ax.axvline(K, linestyle="--", label="Strike Price")
ax.set_title("Option Payoff at Expiration")
ax.set_xlabel("Stock Price at Expiration")
ax.set_ylabel("Profit / Loss")
ax.legend()
ax.grid(True)

st.pyplot(fig)


st.header("Scenario Table")

scenario_prices = np.linspace(S * 0.8, S * 1.2, 9)
scenario_payoff = option_payoff(scenario_prices, K, price, option_type)

scenario_df = pd.DataFrame({
    "Stock Price at Expiration": scenario_prices,
    "Profit / Loss": scenario_payoff,
})

st.dataframe(scenario_df, use_container_width=True)

st.header("Option Price Sensitivity Heatmap")

st.write(
    """
    This heatmap shows how the theoretical option price changes as the stock price
    and volatility change. This helps visualize how sensitive the option is to
    movement in the underlying stock and implied volatility.
    """
)

stock_prices = np.linspace(S * 0.75, S * 1.25, 10)
volatility_levels = np.linspace(max(0.01, sigma * 0.5), sigma * 1.5, 10)

heatmap_data = []

for vol in volatility_levels:
    row = []
    for stock_price in stock_prices:
        option_value = black_scholes_price(
            stock_price,
            K,
            T,
            r,
            vol,
            option_type
        )
        row.append(option_value)
    heatmap_data.append(row)

heatmap_df = pd.DataFrame(
    heatmap_data,
    index=[f"{vol:.0%}" for vol in volatility_levels],
    columns=[f"${price:.2f}" for price in stock_prices],
)

st.dataframe(heatmap_df, use_container_width=True)

fig_heatmap, ax_heatmap = plt.subplots(figsize=(10, 5))
heatmap = ax_heatmap.imshow(heatmap_data, aspect="auto")

ax_heatmap.set_title("Option Price Sensitivity")
ax_heatmap.set_xlabel("Stock Price")
ax_heatmap.set_ylabel("Volatility")

ax_heatmap.set_xticks(range(len(stock_prices)))
ax_heatmap.set_xticklabels([f"${price:.0f}" for price in stock_prices])

ax_heatmap.set_yticks(range(len(volatility_levels)))
ax_heatmap.set_yticklabels([f"{vol:.0%}" for vol in volatility_levels])

fig_heatmap.colorbar(heatmap, ax=ax_heatmap, label="Option Price")

st.pyplot(fig_heatmap)

st.header("Project Notes")

st.markdown(
    """
    **Black-Scholes assumptions:**
    - European-style option
    - Constant volatility
    - Constant risk-free rate
    - No dividends
    - Lognormal stock price distribution

    **Important limitation:**  
    Real markets may violate these assumptions. This dashboard is for educational
    and research purposes, not live trading advice.
    """
)
