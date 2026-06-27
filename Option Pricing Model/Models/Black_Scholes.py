import numpy as np
from scipy.stats import norm

def black_scholes(spot_price, strike_price, risk_free_rate, 
                  time_to_expiry, volatility, option_type="call"):
    """
    Calculate Black-Scholes option price for European options.
    
    Parameters:
    -----------
    spot_price : float - Current price of underlying asset (S)
    strike_price : float - Exercise price (K)
    risk_free_rate : float - Risk-free interest rate (r)
    time_to_expiry : float - Time to expiration in years (T)
    volatility : float - Standard deviation of returns (σ)
    option_type : str - "call" or "put"
    
    Returns:
    --------
    float - Option price
    """
    # Calculate d1 and d2
    d1 = (np.log(spot_price / strike_price) + 
          (risk_free_rate + volatility**2 / 2) * time_to_expiry) / \
         (volatility * np.sqrt(time_to_expiry))
    
    d2 = d1 - volatility * np.sqrt(time_to_expiry)
    
    # Calculate option price
    if option_type == "call":
        price = (spot_price * norm.cdf(d1) - 
                 strike_price * np.exp(-risk_free_rate * time_to_expiry) * 
                 norm.cdf(d2))
    elif option_type == "put":
        price = (strike_price * np.exp(-risk_free_rate * time_to_expiry) * 
                 norm.cdf(-d2) - spot_price * norm.cdf(-d1))
    else:
        raise ValueError("Invalid option type. Use 'call' or 'put'.")
    
    return price