import pandas as pd

# Load AI analysis results
data = pd.read_csv("data/analysis_results.csv")

print("\n===== THINK9 VOICE: PATTERN AGENT =====")

# Count issues by category
category_counts = data["category"].value_counts()

print("\n--- Issues by Category ---")
print(category_counts)

# Count issues by severity
severity_counts = data["severity"].value_counts()

print("\n--- Issues by Severity ---")
print(severity_counts)

# Count issues by brand
brand_counts = data["brand"].value_counts()

print("\n--- Feedback by Brand ---")
print(brand_counts)

# Find high-severity feedback
high_severity = data[data["severity"].str.lower() == "high"]

print("\n--- HIGH SEVERITY ISSUES ---")
print(high_severity[["brand", "category", "issue", "feedback"]].to_string(index=False))

import os
from dotenv import load_dotenv
from groq import Groq

# Load API key
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

# Connect to Groq
client = Groq(api_key=api_key)

# Prepare the pattern information for the AI
pattern_summary = f"""
Category counts:
{category_counts.to_string()}

Severity counts:
{severity_counts.to_string()}

Brand counts:
{brand_counts.to_string()}

High severity issues:
{high_severity[["brand", "category", "issue"]].to_string(index=False)}
"""

# Ask AI to interpret the patterns
response = client.chat.completions.create(
	model="openai/gpt-oss-20b",
	messages=[
		{
			"role": "system",
			"content": """
You are the Pattern Intelligence Agent for Think9.

Think9 operates multiple consumer brands.

Analyze the customer feedback patterns provided to you.

Identify:
1. The most important recurring problem
2. Whether the problem appears across multiple brands
3. The likely business impact
4. A recommended central action
5. One potential growth opportunity if visible

Return a concise executive-level analysis.
"""
		},
		{
			"role": "user",
			"content": pattern_summary
		}
	]
)

print("\n===== AI PATTERN INSIGHTS =====")
print(response.choices[0].message.content)