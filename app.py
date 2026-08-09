import pandas as pd

# Load customer feedback
data = pd.read_csv("data/feedback.csv")

# Basic statistics
total_feedback = len(data)
average_rating = data["rating"].mean()
brand_count = data["brand"].nunique()
negative_feedback = len(data[data["rating"] <= 2])

print("\n===== THINK9 VOICE =====")
print(f"Total feedback: {total_feedback}")
print(f"Number of brands: {brand_count}")
print(f"Average rating: {average_rating:.2f}")
print(f"Negative feedback: {negative_feedback}")