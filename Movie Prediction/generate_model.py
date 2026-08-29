import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
import pickle
import os

# Create models directory if it doesn't exist
if not os.path.exists('models'):
    os.makedirs('models')

# 1. Generate Synthetic Data
np.random.seed(42)
num_samples = 1000

data = {
    'Budget': np.random.uniform(5, 200, num_samples),           # 5M to 200M
    'IMDb_Rating': np.random.uniform(1, 10, num_samples),       # 1 to 10
    'Star_Power': np.random.uniform(1, 10, num_samples),        # 1 to 10
    'Screens': np.random.randint(100, 5000, num_samples)        # 100 to 5000
}

df = pd.DataFrame(data)

# Target Logic: Hit (1) or Flop (0)
def determine_success(row):
    score = 0
    if row['IMDb_Rating'] > 7.0: score += 2
    if row['Star_Power'] > 7.0: score += 2
    if row['Screens'] > 2000: score += 1
    if row['Budget'] > 100 and row['IMDb_Rating'] < 5: score -= 2
    
    # Adding some noise
    success_prob = 1 / (1 + np.exp(-(score - 2))) # Sigmoid-ish
    return 1 if np.random.random() < success_prob else 0

df['Success'] = df.apply(determine_success, axis=1)

# 2. Train Model
X = df.drop(['Success', 'Star_Power'], axis=1)
y = df['Success']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

clf = DecisionTreeClassifier(max_depth=5, random_state=42)
clf.fit(X_train, y_train)

# 3. Evaluate
y_pred = clf.predict(X_test)
print(f"Model Accuracy: {accuracy_score(y_test, y_pred) * 100:.2f}%")

# 4. Save Model
with open('models/movie_model.pkl', 'wb') as f:
    pickle.dump(clf, f)

print("Model saved to models/movie_model.pkl")
df.to_csv('movie_data.csv', index=False)
print("Dataset saved to movie_data.csv")
