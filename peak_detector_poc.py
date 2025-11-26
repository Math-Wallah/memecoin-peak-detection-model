import pandas as pd
import numpy as np

# --- 1. Synthetic Data Generation ---
def generate_mock_data(n_samples=1000):
    """
    Generates a synthetic time-series dataset simulating a memecoin's price and volume.
    """
    np.random.seed(42)
    timestamps = pd.to_datetime(pd.date_range(start='2025-11-25', periods=n_samples, freq='1min'))
    
    # Simulate a price pump (exponential growth) and a dump
    price_base = 1 + np.cumsum(np.random.normal(0.001, 0.005, n_samples))
    
    # Introduce a "pump" event around the middle
    pump_start = n_samples // 3
    pump_end = n_samples // 2
    price_base[pump_start:pump_end] += np.cumsum(np.linspace(0.01, 0.1, pump_end - pump_start))
    
    # Introduce a "dump" event shortly after the peak
    dump_start = pump_end + 50
    dump_end = dump_start + 50
    price_base[dump_start:dump_end] -= np.cumsum(np.linspace(0.1, 0.01, dump_end - dump_start))
    
    # Add some noise
    price = price_base + np.random.normal(0, 0.01, n_samples)
    
    # Simulate volume (spikes during pump/dump)
    volume = np.random.randint(1000, 5000, n_samples)
    volume[pump_start:dump_end] *= 5
    
    # Mock on-chain and social data (simplified SIPLW)
    whale_inflow_volume = np.zeros(n_samples)
    # Simulate whale transfers just before the dump
    whale_inflow_volume[dump_start - 10: dump_start] = np.random.randint(50000, 100000, 10)
    
    df = pd.DataFrame({
        'timestamp': timestamps,
        'price': price,
        'volume': volume,
        'whale_inflow_volume': whale_inflow_volume,
    })
    
    return df

# --- 2. Feature Engineering (Simplified SIPLW) ---
def engineer_features(df):
    """
    Calculates simplified SIPLW features for the PoC.
    """
    # P: Price Performance - Rate of Change (ROC)
    df['price_roc_5min'] = df['price'].pct_change(periods=5) * 100
    
    # L: Liquidity/Volume - Volume Rate of Change (ROC)
    df['volume_roc_5min'] = df['volume'].pct_change(periods=5) * 100
    
    # W: Whale Behavior - Mock Whale Activity Index (Moving average of whale inflow)
    df['whale_activity_index'] = df['whale_inflow_volume'].rolling(window=5).mean()
    
    # Fill NaN values created by rolling/pct_change with 0 (assuming no change/activity)
    df = df.fillna(0)
    
    return df

# --- 3. Rule-Based Peak Detection Logic ---
def apply_peak_detection_rules(df):
    """
    Applies a set of heuristic rules based on the SIPLW features to generate a sell signal.
    This replaces the complex AI model for the Proof-of-Concept.
    """
    # Rule 1: Price momentum is slowing down (Price ROC drops significantly)
    # We look for a drop in the 5-minute ROC after a period of high ROC.
    df['price_roc_change'] = df['price_roc_5min'].diff()
    
    # Rule 2: High Whale Activity (Whales are moving tokens, suggesting a dump is imminent)
    # We look for a spike in the whale activity index.
    
    # Rule 3: Volume is still high, but price is decelerating (Suggests distribution/selling)
    
    # Combine rules into a single 'Sell Score' (simplified probability)
    # Score is based on: (Whale Activity Spike) + (Price Deceleration)
    
    # Normalize whale activity for scoring (simple min-max scaling for PoC)
    max_whale = df['whale_activity_index'].max()
    df['normalized_whale'] = df['whale_activity_index'] / max_whale if max_whale > 0 else 0
    
    # Price Deceleration Score: High score when price_roc_change is highly negative
    # We use a simple threshold on the negative change in ROC
    df['deceleration_score'] = np.where(df['price_roc_change'] < -0.5, 0.5, 0)
    
    # Final Sell Score (Mock Probability)
    # A simple additive model for the PoC:
    df['sell_score'] = df['normalized_whale'] * 0.5 + df['deceleration_score'] * 0.5
    
    return df

# --- 4. Sell Logic Simulation ---
def simulate_trading(df, sell_score_threshold=0.7):
    """
    Simulates the trading logic based on the calculated sell score.
    """
    print(f"\n--- Trading Simulation (Sell Score Threshold: {sell_score_threshold}) ---")
    
    # Find the actual peak price in the simulation data
    peak_price_index = df['price'].idxmax()
    peak_price_time = df.loc[peak_price_index, 'timestamp']
    
    sell_triggered = False
    
    # Start simulation after the initial 5 minutes to allow for feature calculation
    for index, row in df.iloc[5:].iterrows():
        if row['sell_score'] > sell_score_threshold and not sell_triggered:
            sell_triggered = True
            sell_price = row['price']
            sell_time = row['timestamp']
            
            print(f"SELL SIGNAL TRIGGERED at {sell_time}")
            print(f"  - Calculated Sell Score: {row['sell_score']:.4f}")
            print(f"  - Sell Price: {sell_price:.4f}")
            print(f"  - Actual Peak Price: {df.loc[peak_price_index, 'price']:.4f} at {peak_price_time}")
            
            # Calculate how close the sell was to the actual peak
            time_difference = (peak_price_time - sell_time).total_seconds() / 60
            price_difference = (df.loc[peak_price_index, 'price'] - sell_price) / df.loc[peak_price_index, 'price'] * 100
            
            if time_difference > 0:
                print(f"  - Sell occurred {time_difference:.2f} minutes BEFORE the actual peak.")
                print(f"  - Price difference from peak: {price_difference:.2f}% (Early Sell)")
            else:
                print(f"  - Sell occurred {abs(time_difference):.2f} minutes AFTER the actual peak.")
                print(f"  - Price difference from peak: {price_difference:.2f}% (Late Sell)")
            
            break
            
    if not sell_triggered:
        print("No sell signal was triggered above the confidence threshold.")

# --- Main Execution ---
if __name__ == "__main__":
    print("Starting Memecoin Peak Detector Proof-of-Concept (Rule-Based Heuristic)...")
    
    # 1. Generate Data
    mock_data = generate_mock_data()
    print(f"Generated {len(mock_data)} minutes of mock data.")
    
    # 2. Engineer Features
    data_with_features = engineer_features(mock_data)
    print("Engineered simplified SIPLW features.")
    
    # 3. Apply Peak Detection Logic
    final_data = apply_peak_detection_rules(data_with_features)
    
    # 4. Simulate Trading
    simulate_trading(final_data, sell_score_threshold=0.7)
    
    print("\nProof-of-Concept execution complete.")
