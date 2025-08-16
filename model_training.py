import pandas as pd
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier
import joblib

# Load dataset
data = pd.read_csv('Data/creditcard.csv')
X = data.drop(['Time', 'Class'], axis=1)
y = data['Class']

# Compute scale_pos_weight for class imbalance
# scale_pos_weight = (# negative class / # positive class)
neg, pos = y.value_counts()
scale_pos_weight = neg / pos

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Train XGBoost model
model = XGBClassifier(
    n_estimators=100,
    max_depth=5,
    learning_rate=0.1,
    scale_pos_weight=scale_pos_weight,

    eval_metric='logloss',
    random_state=42
)
model.fit(X_train, y_train)

# Evaluate
accuracy = model.score(X_test, y_test)
print(f"Accuracy: {accuracy * 100:.2f}%")

# Save model
joblib.dump(model, 'fraud_xgboost_model.pkl')
print("Model saved as fraud_xgboost_model.pkl")

