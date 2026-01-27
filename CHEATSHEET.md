# AI-Assisted Development - Quick Reference Cheat Sheet

## The Plan → Build → Verify → Integrate Loop

```
1. PLAN    → Break down into small functions
2. BUILD   → Generate one function at a time
3. VERIFY  → Test each function independently
4. INTEGRATE → Connect verified pieces
```

---

## Effective Prompting Patterns

### ❌ Vague Prompt
"Build me a data pipeline"

### ✅ Specific Prompt
"Write a Python function called `fetch_data()` that makes a GET request to https://jsonplaceholder.typicode.com/users and returns the JSON response as a list. Include error handling for request failures and a 10-second timeout."

---

## Claude Prompt Templates

### Planning Phase
```
I need to build a data pipeline that [description].
What are the main functions I should break this into?
For each function, suggest:
- Function name
- Input parameters
- Return type
- Main responsibility
```

### Building Phase
```
Write a Python function called [function_name] that:
1. [First requirement]
2. [Second requirement]
3. [Third requirement]

Use these constraints:
- Python 3.9+
- Include type hints
- Add error handling
- Include a docstring
```

### Verification Phase
```
Write pytest tests for this function:
[paste your function]

Test these scenarios:
- Happy path (normal case)
- Edge case: [describe]
- Error case: [describe]
```

### Debugging Phase
```
This function is giving me an error:
[paste your code]

Error message:
[paste error]

What's wrong and how can I fix it?
```

---

## Common Pitfalls & Fixes

### Pitfall: Generated code doesn't run
**Fix**: Ask for smaller pieces. Instead of "build the pipeline", ask for "write just the fetch_data function"

### Pitfall: AI uses libraries you don't have
**Fix**: Specify constraints: "Use only: requests, sqlite3, pathlib (standard library)"

### Pitfall: Code works once then breaks
**Fix**: Ask: "What edge cases should I handle in this function?"

### Pitfall: Can't figure out what's wrong
**Fix**: Ask Claude to explain: "Walk me through what this code does line by line"

### Pitfall: AI keeps suggesting same wrong answer
**Fix**: Rephrase your question completely. Or take a break and come back.

---

## Testing Shortcuts

### Quick Manual Test (Before pytest)
```python
if __name__ == "__main__":
    # Test fetch_data
    users = fetch_data()
    print(f"Fetched {len(users)} users")
    print(f"First user: {users[0]['name']}")
```

### Pytest Basics
```python
def test_fetch_data():
    users = fetch_data()
    assert isinstance(users, list)
    assert len(users) > 0
    assert 'name' in users[0]
```

Run with: `pytest tests/test_pipeline.py -v`

---

## Debugging Tips

### When code fails:
1. Read the error message carefully (last line usually tells you what's wrong)
2. Check line number mentioned in error
3. Print intermediate values: `print(f"users = {users}")`
4. Ask Claude: "I'm getting [error]. My code is [paste]. What's wrong?"

### When unsure if code is correct:
1. Add print statements
2. Test with simple input
3. Ask Claude: "How can I test if this function works correctly?"

---

## Workshop-Specific Helpers

### Database Connection
```python
import sqlite3
from pathlib import Path

db_path = Path(__file__).parent.parent / "data" / "users.db"
conn = sqlite3.connect(db_path)
cursor = conn.cursor()
# ... do work ...
conn.close()
```

### API Endpoint
```
https://jsonplaceholder.typicode.com/users
```

### Database Schema
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    name TEXT,
    username TEXT,
    email TEXT,
    phone TEXT,
    website TEXT,
    company_name TEXT,
    city TEXT,
    zipcode TEXT,
    created_at TIMESTAMP
)
```

---

## When to Ask for Help

✅ **Do ask facilitator** if:
- You're stuck on same issue for >10 minutes
- Error message doesn't make sense
- Setup issues (imports not working, etc.)

❌ **Don't ask facilitator** to:
- Write your code for you
- Fix small syntax errors (Claude can do this!)
- Complete the exercise for you

The point is learning, not finishing!

---

## After the Workshop

### Practice This Workflow
Apply Plan → Build → Verify → Integrate to your next task:
1. Break it down first (Plan)
2. Build one small piece at a time (Build)
3. Test each piece (Verify)
4. Connect pieces (Integrate)

### Keep Learning
- Practice with small projects
- Try different AI assistants (Claude, ChatGPT, GitHub Copilot)
- Share learnings with your team
- Attend Modules 2, 3, 4!

---

**Remember**: AI is a tool, not a replacement for thinking.
Your judgment + AI's speed = Powerful combination 🚀
