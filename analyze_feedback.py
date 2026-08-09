import os
import json
import pandas as pd
from dotenv import load_dotenv
from groq import Groq

# Load API key
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

# Connect to Groq
client = Groq(api_key=api_key)

# Load customer feedback
data = pd.read_csv("data/feedback.csv")


def analyze_review(review):
    """
    Send one customer review to the AI
    and return its analysis.
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": """
You are a customer feedback analysis agent.

Analyze the customer's feedback and return ONLY valid JSON.

Use exactly these fields:

{
    "sentiment": "positive, neutral, or negative",
    "category": "packaging, product_quality, pricing, delivery, or other",
    "issue": "main issue or positive point",
    "severity": "low, medium, or high",
    "recommended_action": "recommended business action"
}

Do not include markdown.
Do not include explanations outside the JSON.
"""
            },
            {
                "role": "user",
                "content": review
            }
        ]
    )

    result = response.choices[0].message.content

    return json.loads(result)


# Store all AI analysis results
results = []

# Analyze every customer review
for index, row in data.iterrows():

    print(f"Analyzing review {index + 1} of {len(data)}...")

    analysis = analyze_review(row["feedback"])

    results.append({
        "brand": row["brand"],
        "source": row["source"],
        "rating": row["rating"],
        "feedback": row["feedback"],
        "sentiment": analysis["sentiment"],
        "category": analysis["category"],
        "issue": analysis["issue"],
        "severity": analysis["severity"],
        "recommended_action": analysis["recommended_action"]
    })


# Convert results into a DataFrame
results_df = pd.DataFrame(results)

# Save the AI analysis
results_df.to_csv("data/analysis_results.csv", index=False)

print("\n===== ANALYSIS COMPLETE =====")
print(f"Reviews analyzed: {len(results_df)}")
print("Results saved to: data/analysis_results.csv")