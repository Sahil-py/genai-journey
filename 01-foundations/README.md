# Phase 1: Foundations

## Module Overview
Build a strong foundation in Python, APIs, and LLM basics before diving into agent systems.

## 1.1 Python Essentials for AI

### Key Concepts
- Async/await for concurrent operations
- Type hints with Pydantic
- Error handling patterns
- Environment management

### Hands-on Tutorial
See: `01_python_async.py`, `02_pydantic_models.py`, `03_error_handling.py`

## 1.2 API Basics

### Topics
- REST API principles
- HTTP methods (GET, POST, PUT, DELETE)
- Status codes and error handling
- Rate limiting and retries
- Authentication (API keys, OAuth)

### Hands-on Tutorial
See: `04_api_basics.py`, `05_fastapi_intro.py`

## 1.3 ML & LLM Fundamentals

### Core Concepts
- **Transformers Architecture**: Understanding attention mechanisms
- **Tokens**: How text is converted to tokens
- **Context Windows**: Managing input length
- **Embeddings**: Vector representations of text
- **Temperature**: Controlling randomness (0 = deterministic, 1 = creative)
- **Top-p (nucleus sampling)**: Alternative to temperature
- **System/User/Assistant roles**: Structuring conversations

### Hands-on Tutorial
See: `06_llm_basics.py`, `07_prompt_engineering.py`, `08_embeddings.py`

## Learning Objectives

By the end of Phase 1, you should be able to:
- [ ] Write async Python code for API calls
- [ ] Create and validate data models with Pydantic
- [ ] Build a simple REST API with FastAPI
- [ ] Make API calls to OpenAI/Anthropic
- [ ] Understand prompt engineering basics
- [ ] Generate and use embeddings
- [ ] Handle errors and implement retry logic

## Projects

### Project 1.1: API Wrapper
Build a Python wrapper for an LLM API with proper error handling and retries.

### Project 1.2: Prompt Comparison Tool
Create a tool to test different prompts and compare outputs.

### Project 1.3: Simple Embedding Search
Build a basic semantic search using embeddings.

## Estimated Time: 2-3 weeks
- Study: 10-15 hours
- Hands-on: 15-20 hours
- Projects: 10-15 hours

## Resources
- [Python AsyncIO Documentation](https://docs.python.org/3/library/asyncio.html)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/)
- [OpenAI API Reference](https://platform.openai.com/docs/api-reference)
- [Prompt Engineering Guide](https://www.promptingguide.ai/)
