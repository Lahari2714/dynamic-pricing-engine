import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestRegressor
import joblib

# Load dataset
data = pd.read_csv("data/pricing.csv")

# Encode categorical data
le = LabelEncoder()
data['category'] = le.fit_transform(data['category'])
data['season'] = le.fit_transform(data['season'])

# Features and target
X = data[['category', 'demand', 'inventory', 'season',
          'competitor_price', 'discount', 'rating']]
y = data['price']

# Train model
model = RandomForestRegressor()
model.fit(X, y)

# Save model
joblib.dump(model, "model/pricing_model.pkl")

print("Model trained with new features!")