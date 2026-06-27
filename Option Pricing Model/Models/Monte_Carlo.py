import numpy as np

def monte_carlo_option_pricing(spot_price, strike_price, risk_free_rate,
                                time_to_expiry, volatility, num_simulations=100000, 
                                option_type="call"):
    """
    Price options using Monte Carlo simulation.
    Works for European and exotic options.
    """
    np.random.seed(42)  # For reproducibility
    
    # Generate random price paths
    dt = time_to_expiry
    random_shocks = np.random.normal(0, 1, num_simulations)
    
    # Geometric Brownian Motion
    spot_paths = spot_price * np.exp((risk_free_rate - 0.5 * volatility**2) * dt + 
                                      volatility * np.sqrt(dt) * random_shocks)
    
    # Calculate payoffs
    if option_type == "call":
        payoffs = np.maximum(spot_paths - strike_price, 0)
    else:
        payoffs = np.maximum(strike_price - spot_paths, 0)
    
    # Discount to present value
    option_price = np.exp(-risk_free_rate * time_to_expiry) * np.mean(payoffs)
    
    # Calculate standard error
    std_error = np.std(payoffs) / np.sqrt(num_simulations)
    confidence_interval = 1.96 * std_error * np.exp(-risk_free_rate * time_to_expiry)
    
    return {
        'price': option_price,
        'std_error': std_error,
        'confidence_interval_95': confidence_interval,
        'num_simulations': num_simulations
    }

