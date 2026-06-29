# AI Data Quality Agent

An intelligent data quality analysis tool powered by Groq AI (Llama 3.3). Upload any CSV file and get instant AI-generated quality reports, issue explanations, and validation rules — all through a clean web dashboard.

---

## What it does

- Scans any CSV file for data quality issues (missing values, wrong types, bad formats)
- Uses AI to explain every issue in plain English with severity ratings (CRITICAL / WARNING / INFO)
- Auto-generates validation rules in Great Expectations format
- Displays everything in a Streamlit web dashboard — no coding needed to use it

---


## Tech stack

| Tool | Purpose |
|---|---|
| Python 3.9+ | Core language |
| Pandas | Reading and profiling CSV data |
| Groq API (Llama 3.3 70b) | AI analysis and rule generation |
| Great Expectations | Validation rule format |
| Streamlit | Web dashboard UI |
| python-dotenv | Secure API key loading |

---

## Getting started

### 1. Clone or download the project

```bash
git clone https://github.com/your-username/ai-data-quality-agent.git
cd ai-data-quality-agent
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# Mac / Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Get a free Groq API key

1. Go to [console.groq.com](https://console.groq.com)
2. Sign up for a free account (no credit card needed)
3. Navigate to **API Keys** and create a new key

### 5. Create your `.env` file

Create a file called `.env` in the project root and add your key:

```
GROQ_API_KEY=your-groq-api-key-here
```

> **Important:** Never share this file or commit it to GitHub. The `.gitignore` already protects it.

### 6. Run the dashboard

```bash
streamlit run app.py
```

Your browser will open automatically at `http://localhost:8501`.

---

## How to use

1. Open the dashboard at `http://localhost:8501`
2. Upload any CSV file using the file uploader
3. Your data will appear in a preview table with key stats
4. Click **Run Quality Analysis** to get an AI-generated report
5. Click **Generate Validation Rules** to get Great Expectations rules

---

## Sample datasets

Two sample CSV files are included in the `data/` folder with intentional data quality issues for testing:

### orders.csv
| Issue | Column | Row |
|---|---|---|
| Missing value | amount | Row 2 |
| Missing value | customer_name | Row 3 |
| Invalid type (text in number field) | amount | Row 4 |
| Missing value | status | Row 6 |
| Invalid date format | order_date | Row 7 |

### employees.csv
| Issue | Column | Row |
|---|---|---|
| Missing name | full_name | Row 3 |
| Missing phone | phone | Rows 4, 12, 19 |
| Invalid salary (text) | salary | Row 5 |
| Invalid date | join_date | Rows 6, 18 |
| Invalid email (no @) | email | Row 11 |
| Invalid age (text) | age | Row 13 |

---

## Running individual scripts

You can also run each component independently from the terminal:

```bash
# Run just the profiler (prints JSON report)
python profiler.py

# Run just the AI analysis
python agent.py

# Run just the rule generator
python rules.py
```

---

## How it works

```
CSV file
   ↓
profiler.py   →  scans columns, counts nulls, checks types, produces JSON
   ↓
agent.py      →  sends JSON to Groq AI → AI returns plain-English analysis
   ↓
rules.py      →  sends JSON to Groq AI → AI returns Great Expectations rules
   ↓
app.py        →  Streamlit dashboard displays everything in the browser
```

---

## Free API alternatives

If Groq is unavailable, you can swap in any of these free alternatives by changing the client code in `agent.py` and `rules.py`:

| Provider | Free tier | Sign up |
|---|---|---|
| Groq | Yes (recommended) | [console.groq.com](https://console.groq.com) |
| Google Gemini | Yes | [aistudio.google.com](https://aistudio.google.com) |
| Hugging Face | Yes | [huggingface.co](https://huggingface.co) |
| Ollama | Yes (local) | [ollama.com](https://ollama.com) |

---

## Requirements

```
pandas
groq
great-expectations
streamlit
python-dotenv
```

Install all at once:

```bash
pip install -r requirements.txt
```

---

## Common errors

| Error | Cause | Fix |
|---|---|---|
| `GROQ_API_KEY not found` | Missing .env file | Create .env with your key |
| `model decommissioned` | Old model name | Use `llama-3.3-70b-versatile` |
| `ModuleNotFoundError` | Missing library | Run `pip install -r requirements.txt` |
| `FileNotFoundError` | CSV path wrong | Make sure file is in the `data/` folder |
| `JSONDecodeError` in rules.py | AI returned non-JSON | Re-run — AI responses can vary |

---

## Future improvements

- Add Slack alerts when CRITICAL issues are found
- Connect to a real database (PostgreSQL, Snowflake) instead of CSV files
- Store quality reports in a database for trend tracking
- Schedule automatic daily quality checks with Apache Airflow
- Add email notifications for data quality failures

