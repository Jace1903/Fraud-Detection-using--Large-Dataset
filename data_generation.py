import random
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Load Kaggle credit card fraud dataset
kaggle_data = pd.read_csv('Data/creditcard.csv')

# 1. Randomly choose number of fraud samples between 2 and 20
fraud_sample_size = random.randint(2, 20)

# 2. Get real fraud transactions and randomly sample with variability
fraud_base = kaggle_data[kaggle_data['Class'] == 1].drop(['Time', 'Class'], axis=1)
fraud_samples = fraud_base.sample(fraud_sample_size, random_state=random.randint(1, 9999)).reset_index(drop=True)

# Add random noise to the fraud samples to vary predictions
fraud_samples += np.random.normal(loc=0.0, scale=0.04, size=fraud_samples.shape)

# 3. Generate remaining legitimate transactions (to total 100 records)
def generate_legit_transaction():
    return {f'V{i}': random.uniform(-1, 1) for i in range(1, 29)} | {'Amount': random.uniform(1, 1000)}

legit_count = 100 - fraud_sample_size
legit_data = [generate_legit_transaction() for _ in range(legit_count)]
legit_df = pd.DataFrame(legit_data)

# 4. Combine both datasets
final_df = pd.concat([fraud_samples, legit_df], ignore_index=True)

# 5. Add timestamp to each row (simulate time-based stream)
start_time = datetime.now()
final_df['timestamp'] = [start_time + timedelta(seconds=30*i) for i in range(len(final_df))]

# 6. Shuffle to simulate randomness
final_df = final_df.sample(frac=1).reset_index(drop=True)

# 7. Save to CSV
final_df.to_csv('simulated_transactions.csv', index=False)
print(f"✅ Simulated Transaction Generated")
