import os
import json
from groq import Groq
from dotenv import load_dotenv
from profiler import profile_dataframe

# Load the API key from .env
load_dotenv()

def run_quality_agent(filepath):
    """
    Profiles the data, then asks AI to interpret
    the quality issues and recommend fixes.
    """

    # Step 1: Profile the data
    print(f"Profiling {filepath}...")
    profile = profile_dataframe(filepath)

    # Step 2: Build the prompt
    prompt = f"""
You are a senior data engineer reviewing a data quality report.

Here is the profiling report for the dataset:
{json.dumps(profile, indent=2)}

Please do the following:
1. List every data quality issue you find (nulls, type problems, suspicious values).
2. Rate each issue: CRITICAL, WARNING, or INFO.
3. Explain in plain English what each issue means for the business.
4. Suggest a specific fix for each issue.

Format your response clearly with sections for each column.
"""

    # Step 3: Call Groq AI
    print("Asking AI to analyze the issues...")
    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",  # updated model
        messages=[{"role": "user", "content": prompt}],
        max_tokens=1500
    )

    # Step 4: Return the analysis
    return response.choices[0].message.content


# Run it
if __name__ == "__main__":
    analysis = run_quality_agent("data/orders.csv")
    print("\n=== AI ANALYSIS ===\n")
    print(analysis)