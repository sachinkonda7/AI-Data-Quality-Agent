import os
import json
from groq import Groq
from dotenv import load_dotenv
from profiler import profile_dataframe

# Load the API key from .env
load_dotenv()

def generate_rules(filepath):
    """
    Asks AI to generate validation rules
    based on the profiling report.
    """

    # Step 1: Profile the data
    print(f"Profiling {filepath}...")
    profile = profile_dataframe(filepath)

    # Step 2: Build the prompt
    prompt = f"""
You are a data engineer. Based on this data quality profile:
{json.dumps(profile, indent=2)}

Generate a JSON object of validation rules.
Return ONLY valid JSON, no explanation, no markdown, no backticks.

Use exactly this format:
{{
  "expectations": [
    {{
      "column": "order_id",
      "rule": "expect_column_values_to_not_be_null",
      "reason": "order_id is a primary key"
    }},
    {{
      "column": "amount",
      "rule": "expect_column_values_to_be_of_type",
      "kwargs": {{"type_": "float"}},
      "reason": "amount should always be a number"
    }}
  ]
}}
"""

    # Step 3: Call Groq AI
    print("Generating validation rules...")
    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",  # updated model
        messages=[{"role": "user", "content": prompt}],
        max_tokens=1000
    )

    raw = response.choices[0].message.content

    # Step 4: Clean up any accidental markdown formatting
    raw = raw.strip()
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
    raw = raw.strip()

    # Step 5: Parse and return the rules
    rules = json.loads(raw)
    return rules


# Run it
if __name__ == "__main__":
    rules = generate_rules("data/orders.csv")
    print("\n=== GENERATED VALIDATION RULES ===\n")
    for exp in rules["expectations"]:
        print(f"  Column  : {exp['column']}")
        print(f"  Rule    : {exp['rule']}")
        print(f"  Reason  : {exp['reason']}")
        print()