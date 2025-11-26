# High-Frequency Labeled Data is Available for P&D Model Training

This dataset provides the foundational, labeled data required to train our real-time memecoin peak detection model.

## Key Features for AI Development

*   **Labeled Events for Supervised Learning:** The core file (`pump_telegram.csv`) provides over 300 documented Pump-and-Dump events, serving as the ground truth (label) for training the classification model.
*   **High-Frequency Transaction Data:** Includes a script to download **tick-level** (sub-minute) price, volume, and buy/sell side data from Binance for each event, crucial for high-frequency trading models.
*   **Pre-Engineered Features:** The repository provides scripts to generate ML-ready features, such as:
    *   Moving standard deviation of rush orders.
    *   Volume and price volatility metrics.
    *   These features are directly applicable to the **P**rice and **L**iquidity components of our SIPLW framework.
*   **Direct Relevance to Peak Detection:** The data is specifically labeled to identify the *start* of the pump, allowing us to train the model to predict the *end* (the dump/peak) based on the preceding high-frequency signals.

## Structure

| File/Script | Purpose | Data Type | Relevance to SIPLW |
| :--- | :--- | :--- | :--- |
| `pump_telegram.csv` | Labeled Ground Truth (Target Variable) | Event Metadata | Supervised Learning Label |
| `downloader.py` | Data Acquisition Script | Tick-Level Price/Volume | P (Price), L (Liquidity) |
| `features.py` | Feature Engineering Script | Derived Metrics | P (Price), L (Liquidity) |
