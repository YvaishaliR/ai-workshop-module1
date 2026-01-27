# Pre-Workshop Setup Instructions (Remote Edition)

**Time Required**: 15 minutes  
**Complete By**: 3 days before the workshop

---

## Overview

To make the most of our remote hands-on workshop, please complete this setup **before** the session. This ensures we can dive straight into learning AI-assisted development techniques.

---

## Step 1: Python Installation

### Check Your Python Version

Open a terminal/command prompt and run:

```bash
python --version
# or
python3 --version
```

**Required**: Python 3.9 or higher

### Install Python (if needed)

**Mac**:
```bash
# Using Homebrew
brew install python@3.11
```

**Windows**:
- Download from [python.org](https://www.python.org/downloads/)
- ✅ Check "Add Python to PATH" during installation

**Linux (Ubuntu/Debian)**:
```bash
sudo apt update
sudo apt install python3.11 python3.11-venv python3-pip
```

**Verification**:
```bash
python3 --version
# Should show: Python 3.9.x or higher
```

---

## Step 2: Clone the Repository

### Option A: Using Git (Recommended)

```bash
# Clone the repository
git clone https://github.com/ngainedi-dg/ai-workshop-module1.git
cd ai-workshop-module1
```

### Option B: Download ZIP

1. Go to: `https://github.com/ngainedi-dg/ai-workshop-module1`
2. Click "Code" → "Download ZIP"
3. Extract to your preferred location
4. Open terminal in that folder

---

## Step 3: Create Virtual Environment

**Why?** Keeps workshop dependencies isolated from your system Python.

### Mac/Linux:
```bash
cd ai-workshop-module1
python3 -m venv venv
source venv/bin/activate
```

Your prompt should now show `(venv)` at the beginning.

### Windows:
```bash
cd ai-workshop-module1
python -m venv venv
venv\Scripts\activate
```

Your prompt should now show `(venv)` at the beginning.

### Troubleshooting: "venv not found"
```bash
# On Ubuntu/Debian
sudo apt install python3.11-venv

# Then retry creating the venv
python3 -m venv venv
```

---

## Step 4: Install Dependencies

With your virtual environment activated:

```bash
pip install -r requirements.txt
```

**Expected output**: Should install `requests`, `pytest`, and their dependencies.

**Verification**:
```bash
pip list
```

You should see:
- `requests`
- `pytest`
- `urllib3`
- Several other packages

---

## Step 5: Initialize the Database

```bash
python data/init_db.py
```

**Expected output**:
```
✅ Database initialized successfully!
📁 Location: data/users.db
📊 Tables created: users
```

**Verification**:
```bash
ls data/
# Should show: init_db.py  users.db
```

---

## Step 6: Verify Your Setup

Run the verification script:

```bash
python setup_verification.py
```

**Expected output**:
```
🔍 Checking Python version... ✅ Python 3.11.x
🔍 Checking required packages... ✅ requests, pytest installed
🔍 Checking database setup... ✅ users.db exists and has correct schema
🔍 Testing API connectivity... ✅ Can reach JSONPlaceholder API

✅ All checks passed! You're ready for the workshop.
```

**IMPORTANT**: Take a screenshot of this success message and post it in the workshop Slack channel with ✅ emoji.

---

## Step 7: Create Claude.ai Account

1. Go to [claude.ai](https://claude.ai)
2. Sign up with your email (free tier is sufficient)
3. Verify your email address
4. Log in and test it by asking: "Hello, can you help me with Python?"

**Note**: You don't need a paid Claude subscription for this workshop.

---

## Step 8: IDE/Editor Setup (Optional but Recommended)

### VS Code (Recommended)
1. Install [VS Code](https://code.visualstudio.com/)
2. Install Python extension
3. Open the `ai-workshop-module1` folder in VS Code
4. Select Python interpreter: `Cmd/Ctrl + Shift + P` → "Python: Select Interpreter" → Choose the `venv` one

### PyCharm
1. Open the `ai-workshop-module1` folder
2. Configure Python interpreter to use `venv`
3. Enable pytest in Settings → Tools → Python Integrated Tools

### Other Editors
Any text editor works! Just ensure you can:
- Edit Python files
- Run commands in terminal
- See file structure

---



## Common Issues & Solutions

### Issue: `python: command not found`
**Solution**: Use `python3` instead of `python`

### Issue: `pip: command not found`
**Solution**: Use `python3 -m pip` instead of `pip`

### Issue: Permission denied when creating venv
**Solution**: 
```bash
# Don't use sudo! Instead:
python3 -m venv venv --without-pip
source venv/bin/activate
curl https://bootstrap.pypa.io/get-pip.py | python
```

### Issue: Database file not created
**Solution**:
```bash
# Ensure you're in the correct directory
pwd  # Should show: .../ai-workshop-module1

# Retry initialization
python data/init_db.py
```

### Issue: API test fails in verification
**Solution**: 
- Check internet connection
- Try: `curl https://jsonplaceholder.typicode.com/users`
- If behind corporate firewall, contact IT

---

## Workshop Day Checklist

Before joining the workshop:

- ✅ Setup verification passed (screenshot posted in Slack)
- ✅ Claude.ai account ready and tested
- ✅ Text editor/IDE open with project
- ✅ Terminal ready with virtual environment activated

**Join 5 minutes early** to:
- Test audio/video one more time
- Get comfortable with screen layout
- Ask any last-minute questions
---


## What's Next?

Once your setup is verified and you've tested Teams, you're all set! 

During the workshop, we'll:
1. Build a complete data pipeline
2. Learn effective AI prompting techniques
3. Compare naive vs. disciplined approaches
4. Practice debugging AI-generated code

**Remote Workshop Tips**:
- Keep your camera on during discussions (optional during coding)
- Use chat for questions - don't interrupt
- Mute when not speaking
- Use reactions (👍, ❓, 🎉) to give quick feedback
- Don't be shy - remote makes it easier to participate!

**See you at the workshop!** 🚀
