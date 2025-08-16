# 📦 Required Libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix

from sklearn.ensemble import RandomForestClassifier
import xgboost as xgb
import lightgbm as lgb

# 🔁 Load Data
df = pd.read_csv("Data/creditcard.csv")  # Replace with your actual file

# Preprocessing
X = df.drop(columns=["Class"])  # All features
y = df["Class"]  # Target variable

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 🧪 Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42, stratify=y)

# Evaluation Function
def evaluate_model(model, name):
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    print(f"\n📊 {name} Performance:")
    print("Accuracy :", accuracy_score(y_test, y_pred))
    print("Precision:", precision_score(y_test, y_pred))
    print("Recall   :", recall_score(y_test, y_pred))
    print("F1 Score :", f1_score(y_test, y_pred))
    print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))

# Random Forest
rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
evaluate_model(rf_model, "Random Forest")

# XGBoost
xgb_model = xgb.XGBClassifier(use_label_encoder=False, eval_metric='logloss')
evaluate_model(xgb_model, "XGBoost")

# ⚡ LightGBM
lgb_model = lgb.LGBMClassifier()
evaluate_model(lgb_model, "LightGBM")
