import pandas as pd
import joblib

# Load data
df = pd.read_csv('simulated_transactions.csv')

# Ensure correct column order
feature_cols = [f'V{i}' for i in range(1, 29)] + ['Amount']
df = df[feature_cols]

# Load model
model = joblib.load('fraud_model.pkl')

# Predict fraud
df['is_fraud'] = model.predict(df)

# Save results
df.to_csv('processed_transactions.csv', index=False)
print(f"Processed {len(df)} transactions. Fraudulent: {df['is_fraud'].sum()}")
