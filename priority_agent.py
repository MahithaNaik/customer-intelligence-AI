import pandas as pd

# Load AI analysis results
data = pd.read_csv("data/analysis_results.csv")

print("\n===== THINK9 VOICE: PRIORITY AGENT =====")

# Calculate priority score
def calculate_priority(row):

    score = 0

    # Severity
    if row["severity"].lower() == "high":
        score += 3
    elif row["severity"].lower() == "medium":
        score += 2
    else:
        score += 1

    # Negative sentiment
    if row["sentiment"].lower() == "negative":
        score += 2

    return score


# Apply priority calculation
data["priority_score"] = data.apply(calculate_priority, axis=1)

# Sort most important issues first
priority_data = data.sort_values(
    by="priority_score",
    ascending=False
)

# Show top 10 priorities
print("\n--- TOP PRIORITIES ---")

print(
    priority_data[
        [
            "brand",
            "category",
            "issue",
            "severity",
            "sentiment",
            "priority_score"
        ]
    ].head(10).to_string(index=False)
)