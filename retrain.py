import pandas as pd
import pickle
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier

# Load dataset
df = pd.read_excel("Telco_customer_churn (1).xlsx")

# Remove unnecessary columns
cols_to_drop = [
    "CustomerID", "Count", "Country", "State", "City",
    "Zip Code", "Lat Long", "Latitude", "Longitude",
    "Churn Label", "Churn Reason", "Churn Score"
]

df = df.drop(columns=cols_to_drop)

# Create encoders
encoders = {}

for col in df.select_dtypes(include="object").columns:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col].astype(str))
    encoders[col] = le

# Features and target
X = df.drop("Churn Value", axis=1)
y = df["Churn Value"]

# Train model
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)

# Save model
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

# Save encoders
with open("encoders.pkl", "wb") as f:
    pickle.dump(encoders, f)

print("✅ model.pkl and encoders.pkl created successfully!")