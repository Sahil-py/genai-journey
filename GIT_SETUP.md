# Git & GitHub Setup Guide

Complete guide to set up Git and push your GenAI learning repository to GitHub.

## Prerequisites

- Git installed on your system
- GitHub account (free)
- SSH key or HTTPS authentication

---

## Step 1: Check Git Installation

```bash
# Check if Git is installed
git --version

# If not installed, install it:
# Ubuntu/Debian:
sudo apt-get install git

# macOS (with Homebrew):
brew install git
```

---

## Step 2: Configure Git

Set up your identity (first time only):

```bash
# Set your name
git config --global user.name "Your Name"

# Set your email (use GitHub email)
git config --global user.email "your.email@example.com"

# Verify configuration
git config --list
```

---

## Step 3: Initialize Git Repository

```bash
# Navigate to your project
cd ~/GENAI

# Initialize Git repository
git init

# Check status
git status
```

---

## Step 4: Create GitHub Repository

### Option A: Using GitHub Website

1. Go to https://github.com
2. Click the "+" icon → "New repository"
3. Repository name: `genai-learning` (or your choice)
4. Description: "My GenAI Learning Journey - Agentic AI, LLMs, and Production Systems"
5. Choose: **Public** (for portfolio) or **Private**
6. ❌ **DO NOT** check "Add README" (we already have one)
7. ❌ **DO NOT** add .gitignore (we have it)
8. Click "Create repository"

### Option B: Using GitHub CLI

```bash
# Install GitHub CLI (if not installed)
# Ubuntu/Debian:
sudo apt install gh

# macOS:
brew install gh

# Authenticate
gh auth login

# Create repository
gh repo create genai-learning --public --source=. --remote=origin
```

---

## Step 5: Set Up SSH Key (Recommended)

SSH is more secure than HTTPS and doesn't require entering passwords.

```bash
# Check for existing SSH keys
ls -la ~/.ssh

# Generate new SSH key (if needed)
ssh-keygen -t ed25519 -C "your.email@example.com"
# Press Enter to accept default location
# Enter a passphrase (optional but recommended)

# Start SSH agent
eval "$(ssh-agent -s)"

# Add SSH key to agent
ssh-add ~/.ssh/id_ed25519

# Copy public key to clipboard
cat ~/.ssh/id_ed25519.pub
# Select and copy the output
```

**Add SSH Key to GitHub:**
1. Go to https://github.com/settings/keys
2. Click "New SSH key"
3. Title: "My Linux Machine" (or your choice)
4. Paste the public key
5. Click "Add SSH key"

**Test connection:**
```bash
ssh -T git@github.com
# Should see: "Hi username! You've successfully authenticated..."
```

---

## Step 6: Connect Local Repository to GitHub

```bash
# Add remote (replace YOUR-USERNAME with your GitHub username)
# Using SSH (recommended):
git remote add origin git@github.com:YOUR-USERNAME/genai-learning.git

# OR using HTTPS:
git remote add origin https://github.com/YOUR-USERNAME/genai-learning.git

# Verify remote
git remote -v
```

---

## Step 7: Initial Commit and Push

```bash
# Check what will be committed
git status

# Add all files
git add .

# Check status again (files should be green)
git status

# Commit with message
git commit -m "Initial commit: GenAI learning structure with 8-phase roadmap"

# Push to GitHub (first time)
git push -u origin main

# If your default branch is 'master', rename it to 'main':
git branch -M main
git push -u origin main
```

---

## Step 8: Verify on GitHub

1. Go to your repository URL: `https://github.com/YOUR-USERNAME/genai-learning`
2. You should see all your files
3. README.md should display automatically

---

## Daily Git Workflow

### When You Make Changes

```bash
# 1. Check what changed
git status

# 2. Add specific files
git add path/to/file.py

# OR add all changes
git add .

# 3. Commit with descriptive message
git commit -m "Complete Python async tutorial"

# 4. Push to GitHub
git push
```

### Good Commit Messages

```bash
# ✅ Good examples:
git commit -m "Add simple chatbot implementation"
git commit -m "Complete RAG tutorial with ChromaDB"
git commit -m "Fix error handling in LLM API wrapper"
git commit -m "Add project: Customer support multi-agent system"

# ❌ Bad examples:
git commit -m "update"
git commit -m "changes"
git commit -m "fix"
```

---

## Useful Git Commands

### Check Status and History

```bash
# See what changed
git status

# See commit history
git log

# See commit history (compact)
git log --oneline

# See what changed in files
git diff
```

### Undo Changes

```bash
# Discard changes in a file (before staging)
git checkout -- path/to/file.py

# Unstage a file (after git add)
git reset path/to/file.py

# Undo last commit (keep changes)
git reset --soft HEAD~1

# Undo last commit (discard changes)
git reset --hard HEAD~1
```

### Branches (Optional for Learning)

```bash
# Create new branch
git checkout -b feature-name

# Switch branches
git checkout main

# List branches
git branch

# Delete branch
git branch -d feature-name
```

---

## Organizing Your Commits

### Recommended Commit Strategy

**Phase-based commits:**
```bash
# When starting a new phase
git commit -m "Start Phase 1: Foundations"

# When completing tutorials
git commit -m "Complete Python async tutorial with examples"
git commit -m "Complete Pydantic models tutorial"

# When finishing a phase
git commit -m "Complete Phase 1: Foundations - All tutorials done"

# When building projects
git commit -m "Project 1: Build simple RAG chatbot"
git commit -m "Project 1: Add vector store integration"
git commit -m "Project 1: Complete - Customer support bot deployed"
```

---

## .gitignore Best Practices

Your `.gitignore` is already set up to exclude:
- ✅ API keys and secrets
- ✅ Virtual environments
- ✅ Cache files
- ✅ Database files
- ✅ Logs

**Important:** Never commit:
- API keys
- Passwords
- Personal data
- Large model files (>100MB)

---

## Adding a Great README

Your README.md is already comprehensive! Consider adding:

### Add badges at the top:

```markdown
# GenAI Learning Path

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub last commit](https://img.shields.io/github/last-commit/YOUR-USERNAME/genai-learning)](https://github.com/YOUR-USERNAME/genai-learning)

**Goal**: Future-proof your career by mastering AI Agents, LLMs, and production-ready GenAI systems
```

### Add progress tracking:

```markdown
## 📊 Learning Progress

- [x] Phase 1: Foundations (2-3 weeks) ✅
- [x] Phase 2: Chatbots (3-4 weeks) ✅
- [ ] Phase 3: Agent Frameworks (4-5 weeks) 🚧
- [ ] Phase 4: Memory Systems (4-5 weeks)
- [ ] Phase 5: Tools & APIs (3-4 weeks)
- [ ] Phase 6: Multi-Agent (4-5 weeks)
- [ ] Phase 7: Production (3-4 weeks)
- [ ] Phase 8: Deployment (3-4 weeks)
```

---

## Repository Structure

Your repo will look like this on GitHub:

```
genai-learning/
├── README.md                 ⭐ Main landing page
├── QUICKSTART.md            📖 Getting started
├── GIT_SETUP.md             🔧 This file
├── requirements.txt          📦 Dependencies
├── pyproject.toml           🔧 Poetry config
├── .gitignore               🚫 Excluded files
├── .env.example             📝 Template for API keys
├── 01-foundations/          📚 Phase 1
├── 02-chatbots/             🤖 Phase 2
├── 03-agent-frameworks/     🔗 Phase 3
├── 04-memory-systems/       💾 Phase 4
├── 05-tools-apis/           🛠️ Phase 5
├── 06-multi-agent/          👥 Phase 6
├── 07-production/           🏭 Phase 7
├── 08-deployment/           🚀 Phase 8
└── projects/                💼 Capstone projects
```

---

## Making Your Repository Stand Out

### 1. Add Screenshots/Demos

Create a `docs/` or `assets/` folder:
```bash
mkdir -p docs/screenshots
# Add screenshots of your projects
git add docs/
git commit -m "Add project screenshots"
```

### 2. Add a LICENSE

```bash
# Create MIT License
cat > LICENSE << 'EOF'
MIT License

Copyright (c) 2026 Your Name

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
EOF

git add LICENSE
git commit -m "Add MIT License"
```

### 3. Add Topics on GitHub

On your GitHub repository page:
1. Click "⚙️ Settings" → "Manage topics"
2. Add: `ai`, `machine-learning`, `llm`, `langchain`, `agents`, `python`, `learning`, `genai`, `tutorial`

---

## Troubleshooting

### "Permission denied (publickey)"
- Set up SSH key (see Step 5)
- Or use HTTPS instead

### "fatal: remote origin already exists"
```bash
git remote remove origin
# Then add it again
```

### Large file error
```bash
# Remove file from tracking
git rm --cached path/to/large-file
# Add to .gitignore
echo "path/to/large-file" >> .gitignore
```

### Merge conflicts
```bash
# If you edited on GitHub web and locally
git pull --rebase
# Fix conflicts in files
git add .
git rebase --continue
```

---

## GitHub Profile Tips

Make your learning visible:

### 1. Pin This Repository
- Go to your GitHub profile
- Click "Customize your pins"
- Select this repository

### 2. Add Description
- Add a bio about learning GenAI
- Link to your repository

### 3. README Profile
Create `YOUR-USERNAME/README.md` repository for your profile page.

---

## Next Steps

1. ✅ Initialize Git repository
2. ✅ Create GitHub repository
3. ✅ Push initial commit
4. 📝 Update README with your progress
5. 🔄 Commit regularly as you learn
6. 📊 Track your progress publicly
7. 🌟 Star repositories you learn from
8. 🤝 Connect with other learners

---

## Quick Reference Card

```bash
# Daily workflow
git status              # Check changes
git add .               # Stage all changes
git commit -m "msg"     # Commit with message
git push               # Push to GitHub

# Check history
git log --oneline      # See commits

# Sync with remote
git pull               # Download changes

# Undo changes
git checkout -- file   # Discard local changes
git reset HEAD file    # Unstage file
```

---

## Questions?

- Git Documentation: https://git-scm.com/doc
- GitHub Guides: https://guides.github.com/
- Git Cheat Sheet: https://education.github.com/git-cheat-sheet-education.pdf

**Happy learning and coding! 🚀**
