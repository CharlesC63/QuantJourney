import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.title("GBM Stock Price Simulator")

# Sidebar inputs - these become interactive sliders/boxes
S0 = st.sidebar.number_input("Initial Price", value=100.0)
mu = st.sidebar.slider("Drift (μ)", 0.0, 0.20, 0.08)
sigma = st.sidebar.slider("Volatility (σ)", 0.05, 0.50, 0.20)
T = st.sidebar.slider("Time Horizon (years)", 0.5, 5.0, 1.0)
n_sims = st.sidebar.slider("Simulations", 10, 500, 100)

# Run simulation
dt = 1/252
n_steps = int(T * 252)
Z = np.random.standard_normal((n_steps, n_sims))
S = np.zeros((n_steps + 1, n_sims))
S[0] = S0
for t in range(1, n_steps + 1):
    S[t] = S[t-1] * np.exp((mu - 0.5*sigma**2)*dt + sigma*np.sqrt(dt)*Z[t-1])

# Plot
fig, ax = plt.subplots()
ax.plot(S, alpha=0.3)
ax.set_xlabel("Trading Days")
ax.set_ylabel("Price")
st.pyplot(fig)

# Stats
st.write(f"**Mean final price:** ${S[-1].mean():.2f}")
st.write(f"**5th percentile:** ${np.percentile(S[-1], 5):.2f}")