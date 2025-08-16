Fraud Detection in Financial Transactions using Big Data
========================================================

📌 Overview
-----------
This project implements a real-time fraud detection system for financial transactions using machine learning and big data techniques. Leveraging the Kaggle Credit Card Fraud Dataset, the system employs an XGBoost classifier to accurately detect fraudulent transactions despite severe class imbalance.

The solution also integrates:
- Real-time transaction simulation
- Fraud detection pipeline
- Interactive dashboard (Streamlit + Plotly)

This makes it a scalable and user-friendly prototype for real-world financial fraud detection systems.


🚀 Features
-----------
- Data Preprocessing:
  - Drops irrelevant features
  - Scales transaction amounts
  - Stratified train-test split to preserve class balance

- Fraud Detection Model:
  - XGBoost classifier with class weighting
  - Evaluated with precision, recall, F1-score, and AUC-ROC

- Real-Time Simulation:
  - `data_generation.py` simulates live transaction streams

- Real-Time Prediction:
  - `real_time_detection.py` applies the trained model to detect fraud
  - Outputs flagged transactions into `processed_transactions.csv`

- Dashboard and Visualization:
  - Built with Streamlit and Plotly
  - Shows fraud vs. non-fraud distribution
  - Daily fraud trend line graphs
  - Interactive pie charts and transaction summary cards


🛠️ Tech Stack
--------------
- Python 3.12
- XGBoost
- Scikit-learn
- Pandas, NumPy
- Streamlit
- Plotly
- Joblib


📂 Project Structure
--------------------
- `data_generation.py`     → Simulates real-time transaction data
- `model_training.py`      → Trains and saves the XGBoost fraud detection model
- `real_time_detection.py` → Detects fraud in incoming transactions
- `processed_transactions.csv` → Stores detected results
- `streamlit_app.py`       → Interactive visualization dashboard


📊 Results
----------
- Model achieved ~99.9% accuracy on test data after handling class imbalance
- Correctly identified fraudulent transactions in simulated real-time streams
- Dashboard provides clear insights for fraud analysts


⚙️ Scalability
--------------
- Designed for horizontal scaling with Dask or Spark
- Can be containerized using Docker
- Supports cloud deployment on AWS, Azure, or GCP
- Extendable to real-time streaming frameworks like Apache Kafka


📖 References
-------------
- Kaggle Credit Card Fraud Detection Dataset
- XGBoost: Chen and Guestrin (2016)
- Scikit-learn: Pedregosa et al. (2011)
- Dal Pozzolo et al. (2015), Carcillo et al. (2019), Bhattacharyya et al. (2011)
