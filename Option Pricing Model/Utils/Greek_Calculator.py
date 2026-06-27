import numpy as np
from scipy.stats import norm

def calculate_greeks(spot_price, strike_price, risk_free_rate, 
                     time_to_expiry, volatility, option_type="call"):
    """
    Calculate all Greeks: Delta, Gamma, Theta, Vega, Rho
    """
    d1 = (np.log(spot_price / strike_price) + 
          (risk_free_rate + volatility**2 / 2) * time_to_expiry) / \
         (volatility * np.sqrt(time_to_expiry))
    
    d2 = d1 - volatility * np.sqrt(time_to_expiry)
    
    # Delta
    if option_type == "call":
        delta = norm.cdf(d1)
    else:
        delta = norm.cdf(d1) - 1
    
    # Gamma (same for call and put)
    gamma = norm.pdf(d1) / (spot_price * volatility * np.sqrt(time_to_expiry))
    
    # Theta
    if option_type == "call":
        theta = ((-spot_price * volatility * norm.pdf(d1) / 
                 (2 * np.sqrt(time_to_expiry))) - 
                 (risk_free_rate * strike_price * np.exp(-risk_free_rate * time_to_expiry) * 
                 norm.cdf(d2)))
    else:
        theta = ((-spot_price * volatility * norm.pdf(d1) / 
                 (2 * np.sqrt(time_to_expiry))) + 
                 (risk_free_rate * strike_price * np.exp(-risk_free_rate * time_to_expiry) * 
                 norm.cdf(-d2)))
    
    # Vega (same for call and put)
    vega = spot_price * norm.pdf(d1) * np.sqrt(time_to_expiry)
    
    # Rho
    if option_type == "call":
        rho = (strike_price * time_to_expiry * np.exp(-risk_free_rate * time_to_expiry) * 
               norm.cdf(d2))
    else:
        rho = (-strike_price * time_to_expiry * np.exp(-risk_free_rate * time_to_expiry) * 
               norm.cdf(-d2))
    
    return {
        'Delta': delta,
        'Gamma': gamma,
        'Theta': theta / 365,  # Daily theta
        'Vega': vega,
        'Rho': rho
    }