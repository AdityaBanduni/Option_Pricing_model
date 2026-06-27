import numpy as np

def binomial_tree_option_pricing(spot_price, strike_price, risk_free_rate,
                                  time_to_expiry, volatility, num_steps=100,
                                  option_type="call", american=False):
    """
    Price options using CRR (Cox-Ross-Rubinstein) binomial tree.
    Supports both European and American options.
    """
    dt = time_to_expiry / num_steps
    
    # Up and down factors
    u = np.exp(volatility * np.sqrt(dt))
    d = 1 / u
    
    # Risk-neutral probability
    p = (np.exp(risk_free_rate * dt) - d) / (u - d)
    
    # Build stock price tree
    stock_tree = np.zeros((num_steps + 1, num_steps + 1))
    for i in range(num_steps + 1):
        for j in range(i + 1):
            stock_tree[j, i] = spot_price * (u ** (i - j)) * (d ** j)
    
    # Build option value tree (backward induction)
    option_tree = np.zeros((num_steps + 1, num_steps + 1))
    
    # Terminal payoff
    for i in range(num_steps + 1):
        if option_type == "call":
            option_tree[i, num_steps] = np.maximum(stock_tree[i, num_steps] - strike_price, 0)
        else:
            option_tree[i, num_steps] = np.maximum(strike_price - stock_tree[i, num_steps], 0)
    
    # Backward induction
    for i in range(num_steps - 1, -1, -1):
        for j in range(i + 1):
            # Continuation value
            continuation = np.exp(-risk_free_rate * dt) * (
                p * option_tree[j, i + 1] + (1 - p) * option_tree[j + 1, i + 1]
            )
            
            if american:
                # Early exercise value
                if option_type == "call":
                    exercise = stock_tree[j, i] - strike_price
                else:
                    exercise = strike_price - stock_tree[j, i]
                option_tree[j, i] = max(continuation, exercise)
            else:
                option_tree[j, i] = continuation
    
    return option_tree[0, 0]

# Example
european_call = binomial_tree_option_pricing(50, 55, 0.05, 1, 0.2, 100, "call", False)
american_call = binomial_tree_option_pricing(50, 55, 0.05, 1, 0.2, 100, "call", True)

print(f"European Call: ₹{european_call:.2f}")
print(f"American Call: ₹{american_call:.2f}")