# Quick Git Setup for Sahil

Your repository: **Sahil-py/genai-journey**

## Run These Commands in Order

### Step 1: Configure Git (First Time Only)
```bash
git config --global user.name "Sahil"
git config --global user.email "your-github-email@example.com"
```
*Replace with your actual GitHub email*

### Step 2: Initialize Repository
```bash
cd ~/GENAI
git init
```

### Step 3: Add Remote Repository

**Option A: Using HTTPS (Simpler for Quick Start)**
```bash
git remote add origin https://github.com/Sahil-py/genai-journey.git
```

**Option B: Using SSH (Better for Long Term)**
```bash
git remote add origin git@github.com:Sahil-py/genai-journey.git
```

### Step 4: Stage All Files
```bash
git add .
```

### Step 5: Create Initial Commit
```bash
git commit -m "Initial commit: GenAI learning structure with 8-phase roadmap"
```

### Step 6: Push to GitHub
```bash
git branch -M main
git push -u origin main
```

---

## If Using HTTPS (Step 3 Option A)

When you run `git push`, GitHub will ask for credentials:
- **Username**: `Sahil-py`
- **Password**: Use a **Personal Access Token** (NOT your GitHub password)

### Create a Personal Access Token:
1. Go to: https://github.com/settings/tokens
2. Click "Generate new token" → "Generate new token (classic)"
3. Name: "GenAI Learning Repo"
4. Select scope: ✅ **repo** (full control)
5. Click "Generate token"
6. **Copy the token** (you won't see it again!)
7. Use this token as your password when pushing

---

## If Using SSH (Step 3 Option B)

### Quick SSH Setup:
```bash
# Generate SSH key (if you don't have one)
ssh-keygen -t ed25519 -C "your-email@example.com"
# Press Enter for all prompts

# Start SSH agent
eval "$(ssh-agent -s)"

# Add your SSH key
ssh-add ~/.ssh/id_ed25519

# Copy your public key
cat ~/.ssh/id_ed25519.pub
```

### Add to GitHub:
1. Copy the output from the cat command
2. Go to: https://github.com/settings/keys
3. Click "New SSH key"
4. Title: "My Linux Machine"
5. Paste the key
6. Click "Add SSH key"

### Test Connection:
```bash
ssh -T git@github.com
# Should say: "Hi Sahil-py! You've successfully authenticated..."
```

---

## After Initial Push

Your repository will be live at:
**https://github.com/Sahil-py/genai-journey**

---

## Daily Workflow (After Setup)

```bash
# When you complete a tutorial or make changes:
cd ~/GENAI
git add .
git commit -m "Complete Python async tutorial"
git push
```

---

## Quick Status Check

```bash
# See what changed
git status

# See commit history
git log --oneline

# See remote repository
git remote -v
```

---

## All Commands in One Block (Copy/Paste Ready)

```bash
# Configure Git (first time only)
git config --global user.name "Sahil"
git config --global user.email "your-email@example.com"

# Initialize and connect
cd ~/GENAI
git init
git remote add origin https://github.com/Sahil-py/genai-journey.git

# Commit and push
git add .
git commit -m "Initial commit: GenAI learning structure with 8-phase roadmap"
git branch -M main
git push -u origin main
```

---

## Need Help?

- Check `GIT_SETUP.md` for detailed instructions
- Check `QUICKSTART.md` to start learning
- Your repo: https://github.com/Sahil-py/genai-journey

**Ready? Start with Step 1! 🚀**
