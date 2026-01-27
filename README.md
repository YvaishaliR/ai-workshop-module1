# AI-Assisted Development Workshop - Module 1

## Building a Data Pipeline with AI Assistance

This is the starter repository for **Module 1: Building a Data Pipeline** from DataGrokr's AI-Assisted Development Workshop.

### What You'll Build

A Python ETL (Extract, Transform, Load) pipeline that:
- Fetches user data from the JSONPlaceholder API
- Transforms and cleans the data
- Loads it into a SQLite database

### Learning Objectives

By the end of this module, you will:
1. **Plan** - Break down complex tasks into small, verifiable pieces
2. **Build** - Write one function at a time using AI assistance
3. **Verify** - Test components independently before integration
4. **Integrate** - Combine verified pieces with confidence

---

## Project Structure

```
ai-workshop-module1/
├── README.md                      # This file
├── PRE_WORKSHOP_SETUP.md          # Detailed setup instructions (in-person)
├── PRE_WORKSHOP_SETUP_REMOTE.md   # Detailed setup instructions (remote)
├── requirements.txt               # Python dependencies
├── setup_verification.py          # Script to verify your setup
├── src/
│   ├── __init__.py
│   ├── pipeline_round1.py        # Round 1: Naive approach (you'll build this)
│   └── pipeline_round2.py        # Round 2: Disciplined approach (you'll build this)
├── data/
│   ├── init_db.py                # Database initialization script
│   └── users.db                  # SQLite database (created by init_db.py)
└── tests/
    ├── test_pipeline_round1.py   # Tests for Round 1 (optional)
    └── test_pipeline_round2.py   # Tests for Round 2 (you'll add tests here)
```

---

## Quick Setup (5 minutes)

### 1. Clone this repository
```bash
git clone <REPO_URL>
cd ai-workshop-module1
```

### 2. Create a virtual environment
```bash
# On Mac/Linux
python3 -m venv venv
source venv/bin/activate

# On Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Initialize the database
```bash
python data/init_db.py
```

### 5. Verify your setup
```bash
python setup_verification.py
```

You should see: ✅ **All checks passed! You're ready for the workshop.**

---

## Workshop Format

### Round 1: The Naive Approach (30 minutes)
**File: `src/pipeline_round1.py`**

Ask Claude to build the entire pipeline at once. Experience the challenges of debugging code generated in bulk.

### Round 2: The Disciplined Approach (60 minutes)
**File: `src/pipeline_round2.py`**

Follow the **Plan → Build → Verify → Integrate** loop:
1. **Plan** (10 min): Break down into functions
2. **Build** (25 min): Generate one function at a time
3. **Verify** (15 min): Test each function independently
4. **Integrate** (10 min): Connect verified pieces

**Note:** Round 2 is a **fresh start** - you won't continue from Round 1. This lets you compare both approaches side-by-side after the workshop.

---

## Requirements

- Python 3.9 or higher
- Claude.ai account (free tier is fine)
- Text editor (VS Code, PyCharm, or your preferred IDE)
- Basic Python knowledge

---

## Data Source

We'll use the **JSONPlaceholder API** - a free fake REST API for testing:
- **Endpoint**: `https://jsonplaceholder.typicode.com/users`
- **Data**: 10 fake users with name, email, address, company info
- **No authentication required**

---

## Need Help?

If you encounter issues during setup:
1. Check `PRE_WORKSHOP_SETUP.md` (or `PRE_WORKSHOP_SETUP_REMOTE.md`) for detailed troubleshooting
2. Reach out to the workshop facilitator
3. **Remote workshops:** Join the optional setup help session
4. **In-person workshops:** Arrive 15 minutes early for setup assistance

---

## About DataGrokr

DataGrokr is a cloud-agnostic data and GenAI engineering firm helping enterprises build scalable data solutions.

**Workshop Contact**: training@datagrokr.com