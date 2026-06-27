# Option Pricing Tool

A comprehensive Python-based tool for pricing European options using multiple models.

## Features
- ✅ Black-Scholes Model
- ✅ Monte Carlo Simulation
- ✅ Binomial Tree (CRR)
- ✅ Greeks Calculation (Delta, Gamma, Theta, Vega, Rho)
- ✅ Interactive Web App (Streamlit)
- ✅ Real-time Data from Yahoo Finance

## Installation
```bash
pip install -r requirements.txt
```

## Usage
```python
from models.black_scholes import black_scholes

price = black_scholes(50, 55, 0.05, 1, 0.2, "call")
print(f"Option Price: ₹{price:.2f}")
```

## Running the Web App
```bash
streamlit run app.py
```

## Project Structure