import os
from dotenv import load_dotenv
from groq import Groq

# Load API key
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

# Connect to Groq
client = Groq(api_key=api_key)

# One customer review
review = "The bottle leaked during delivery and half the product was wasted."

# Ask the AI to analyze the review
response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "system",
            "content": """
You are a customer feedback analysis assistant.

Analyze customer feedback and return:
1. Sentiment
2. Category
3. Issue
4. Severity
5. Recommended action

Keep the answer concise.
"""
        },
        {
            "role": "user",
            "content": review
        }
    ]
)

# Display the result
print("\n===== AI ANALYSIS =====")
print(response.choices[0].message.content)