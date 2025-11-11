import pandas as pd

# Load dataset
data = pd.read_csv("data/Fertilizer Prediction.csv")

# Print column names
print("Model was trained with these features:", data.drop(columns=['Fertilizer Name']).columns.tolist())
