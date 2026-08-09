import os
import pandas as pd
from dotenv import load_dotenv
from groq import Groq

# Load API key
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

# Connect to Groq
client = Groq(api_key=api_key)

# Load analysis results
data = pd.read_csv("data/analysis_results.csv")

# Find high-priority issues
high_priority = data[
    (data["severity"].str.lower() == "high") &
    (data["sentiment"].str.lower() == "negative")
]

# Prepare information for the AI
issue_summary = high_priority[
    ["brand", "category", "issue", "recommended_action"]
].to_string(index=False)

print("\n===== THINK9 VOICE: RECOMMENDATION AGENT =====")

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "system",
            "content": """
You are the Recommendation Agent for Think9.

Think9 operates multiple consumer brands.

Review the high-priority customer issues provided to you.

Your job is to recommend practical CENTRAL actions
that could solve recurring problems across multiple brands.

Provide:

1. Critical problem
2. Brands affected
3. Recommended central action
4. Team responsible
5. Expected business impact

Do not invent specific facts that are not present in the data.
Keep the response concise and executive-friendly.
"""
        },
        {
            "role": "user",
            "content": issue_summary
        }
    ]
)

print(response.choices[0].message.content)