# Quick Start Guide

Get started with GenAI learning in 5 minutes!

## Prerequisites

- Python 3.11 or higher
- Git
- Text editor (VS Code recommended)
- API keys (OpenAI or Anthropic)

## Setup Instructions

### 1. Clone/Navigate to Repository

```bash
cd ~/GENAI
```

### 2. Create Virtual Environment

```bash
# Create virtual environment
python3.11 -m venv venv

# Activate it
source venv/bin/activate  # On Linux/Mac
# or
.\venv\Scripts\activate  # On Windows
```

### 3. Install Dependencies

```bash
# Option 1: Using pip
pip install -r requirements.txt

# Option 2: Using poetry (recommended)
pip install poetry
poetry install
```

### 4. Set Up Environment Variables

```bash
# Copy example env file
cp .env.example .env

# Edit .env and add your API keys
nano .env  # or use your favorite editor
```

Add your API keys:
```
OPENAI_API_KEY=sk-your-key-here
ANTHROPIC_API_KEY=sk-ant-your-key-here
```

### 5. Verify Installation

```bash
# Test Python async
python 01-foundations/01_python_async.py

# Test Pydantic models
python 01-foundations/02_pydantic_models.py

# Test LLM basics (requires API key)
python 01-foundations/06_llm_basics.py
```

## Your First Agent

Create a simple chatbot in 5 minutes:

```python
# my_first_agent.py
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def chat(message):
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful AI assistant."},
            {"role": "user", "content": message}
        ]
    )
    return response.choices[0].message.content

# Try it!
print(chat("What is an AI agent?"))
```

## Learning Path

### Week 1-2: Foundations
- [ ] Complete Python async tutorial
- [ ] Learn Pydantic models
- [ ] Understand LLM basics
- [ ] Practice prompt engineering

### Week 3-4: Chatbots
- [ ] Build simple chatbot
- [ ] Add conversation memory
- [ ] Implement intent routing
- [ ] Try different frameworks

### Week 5-8: Agents
- [ ] Learn LangChain
- [ ] Build RAG system
- [ ] Create custom tools
- [ ] Multi-agent collaboration

### Week 9-12: Production
- [ ] Add monitoring
- [ ] Implement security
- [ ] Deploy to cloud
- [ ] Build capstone project

## Daily Learning Routine

### 30 minutes/day plan:
- **10 min**: Read documentation/tutorials
- **15 min**: Hands-on coding
- **5 min**: Review and take notes

### 1 hour/day plan:
- **15 min**: Theory and concepts
- **35 min**: Build and experiment
- **10 min**: Document learnings

### 2+ hours/day plan:
- **30 min**: Study materials
- **1 hour**: Project work
- **30 min**: Community engagement

## Tips for Success

1. **Learn by Building**
   - Don't just read, code along
   - Break things and fix them
   - Start simple, then expand

2. **Use Free Resources**
   - OpenAI free tier: $5 credit
   - Local models: Ollama (free)
   - Documentation: All free

3. **Join Communities**
   - LangChain Discord
   - Reddit: r/LocalLLaMA
   - GitHub Discussions
   - Twitter/X AI community

4. **Track Progress**
   - Keep a learning journal
   - Build a portfolio
   - Share your projects

5. **Stay Updated**
   - Follow AI news
   - Read research papers
   - Try new frameworks

## Common Issues

### "Module not found"
```bash
pip install [module-name]
```

### "API key not found"
```bash
# Make sure .env file exists and has your keys
cat .env
```

### "Rate limit exceeded"
```bash
# Wait a moment or upgrade your API plan
# Use local models for practice
```

### "Out of tokens"
```bash
# Reduce max_tokens in your requests
# Use cheaper models (gpt-3.5 instead of gpt-4)
```

## Useful Commands

```bash
# Activate virtual environment
source venv/bin/activate

# Install package
pip install package-name

# Run Python file
python path/to/file.py

# Check Python version
python --version

# List installed packages
pip list

# Deactivate virtual environment
deactivate
```

## Resources Cheatsheet

### Documentation
- [OpenAI API](https://platform.openai.com/docs)
- [LangChain](https://python.langchain.com/)
- [FastAPI](https://fastapi.tiangolo.com/)

### Learning
- [Prompt Engineering Guide](https://www.promptingguide.ai/)
- [DeepLearning.AI Courses](https://www.deeplearning.ai/)
- [Hugging Face Learn](https://huggingface.co/learn)

### Tools
- [OpenAI Playground](https://platform.openai.com/playground)
- [LangSmith](https://smith.langchain.com/)
- [Ollama](https://ollama.ai/) - Local models

## What's Next?

After setup:
1. Go to `01-foundations/` and start with README.md
2. Work through tutorials in order
3. Build the projects
4. Share your progress!

## Need Help?

- Check the README in each module
- Read the code comments
- Search GitHub issues
- Ask in Discord communities
- Stack Overflow for specific errors

---

**Remember**: Everyone starts somewhere. Don't be afraid to make mistakes - that's how you learn!

Happy learning! 🚀
