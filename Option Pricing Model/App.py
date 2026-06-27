import streamlit as st
import numpy as np
from models.black_scholes import black_scholes
from utils.Greeks_calculator import calculate_greeks

st.title("📊 Option Pricing Calculator")
st.markdown("Black-Scholes Model for European Options")

# Input parameters
col1, col2 = st.columns(2)
with col1:
    spot_price = st.number_input("Spot Price (₹)", value=50.0, step=1.0)
    strike_price = st.number_input("Strike Price (₹)", value=50.0, step=1.0)
    volatility = st.slider("Volatility (%)", 1, 200, 20) / 100
with col2:
    time_to_expiry = st.number_input("Time to Expiry (years)", value=1.0, step=0.1)
    risk_free_rate = st.slider("Risk-Free Rate (%)", 0, 20, 5) / 100

option_type = st.radio("Option Type", ["Call", "Put"])

if st.button("Calculate"):
    option_type_str = "call" if option_type == "Call" else "put"
    
    price = black_scholes(spot_price, strike_price, risk_free_rate, 
                          time_to_expiry, volatility, option_type_str)
    greeks = calculate_greeks(spot_price, strike_price, risk_free_rate, 
                              time_to_expiry, volatility, option_type_str)
    
    st.metric("Option Price", f"₹{price:.2f}")
    
    st.subheader("Greeks")
    col1, col2, col3, col4, col5 = st.columns(5)
    col1.metric("Delta", f"{greeks['Delta']:.3f}")
    col2.metric("Gamma", f"{greeks['Gamma']:.4f}")
    col3.metric("Theta", f"{greeks['Theta']:.4f}")
    col4.metric("Vega", f"{greeks['Vega']:.3f}")
    col5.metric("Rho", f"{greeks['Rho']:.3f}")