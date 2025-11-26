# Implementation Plan: Proof-of-Concept for Memecoin Peak Detection AI

This plan outlines the steps to create a **Proof-of-Concept (PoC)** Python script that demonstrates the core logic of the proposed AI system: feature engineering and peak detection classification. Due to the complexity of real-time data streaming and the need for a large, labeled dataset, the PoC will use a simplified, synthetic approach.

## 1. PoC Scope and Simplifications

| Component | Technical Design (Full System) | Proof-of-Concept (PoC) Implementation | Rationale |
| :--- | :--- | :--- | :--- |
| **Data Source** | Real-time DEX/On-Chain/Social APIs | **Synthetic Data Generation** (using `numpy` and `pandas`) | Cannot access real-time, high-frequency data streams in the sandbox. |
| **Feature Set** | Full SIPLW (Social, Interactions, Price, Liquidity, Whale) | **Simplified SIPLW Features** (Price ROC, Volume ROC, Mock Whale Index) | Focus on demonstrating the feature calculation logic. |
| **Core AI Model** | LSTM/RNN | **Gradient Boosting Machine (GBM)** (using `scikit-learn`) | GBMs are faster to train, require less data, and are robust for classification PoCs. |
| **Execution** | High-Frequency Trading Bot | **Simulated Sell Signal** (a simple print statement) | Focus is on the prediction logic, not the trading execution. |

## 2. Implementation Steps

### Step 2.1: Setup and Dependencies
*   Install necessary Python libraries: `pandas`, `numpy`, `scikit-learn`.

### Step 2.2: Synthetic Data Generation (`generate_mock_data` function)
*   Create a time-series DataFrame with columns for: `timestamp`, `price`, `volume`, and a mock `whale_inflow_volume`.
*   Simulate a "pump" and a subsequent "dump" by generating a target variable `dump_event` (1 for dump, 0 otherwise).

### Step 2.3: Feature Engineering (`engineer_features` function)
*   Implement functions to calculate the simplified SIPLW features:
    *   **Price ROC:** Rate of Change of Price over a short window (e.g., 5 minutes).
    *   **Volume ROC:** Rate of Change of Trading Volume over a short window.
    *   **Whale Inflow Index:** A normalized measure of mock whale activity.

### Step 2.4: Model Training and Prediction (`train_and_predict` function)
*   Use the generated features and the `dump_event` label to train a `RandomForestClassifier` (a simple, effective GBM alternative for PoC).
*   The model will output a probability $P(\text{Dump Event})$.

### Step 2.5: Sell Logic Simulation (`simulate_trading` function)
*   Iterate through the data and apply the sell logic:
    $$\text{If } P(\text{Dump Event}) > \text{Confidence Threshold} \text{ then Trigger Sell Signal}$$
*   The Confidence Threshold ($\theta$) will be set to a reasonable value (e.g., 0.7) for demonstration.

## 3. Deliverable

A single, well-commented Python script (`peak_detector_poc.py`) that executes the entire pipeline from synthetic data generation to simulated sell signal. This script will serve as the foundation for the full-scale system development.
