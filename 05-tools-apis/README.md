# Phase 5: Tools & Function Calling

## Module Overview
Build and integrate tools for agents to interact with the world.

## 5.1 Function Calling Basics

### Concepts
- **Function Schemas**: JSON schema for tools
- **Parallel Function Calling**: Multiple tools at once
- **Tool Choice**: Auto, required, or specific tool
- **Structured Outputs**: Reliable JSON responses

### Hands-on Tutorials
See: `01_function_calling_basics.py`, `02_parallel_functions.py`

## 5.2 Custom Tool Creation

### Tool Types
1. **Search Tools**: Web search, database queries
2. **API Tools**: External service integration
3. **Calculation Tools**: Math, data analysis
4. **Code Execution**: Run Python, shell commands
5. **File Operations**: Read, write, process files

### Hands-on Tutorials
See: `03_custom_tools.py`, `04_api_tools.py`, `05_code_execution.py`

## 5.3 Popular Tool Integrations

### Pre-built Tools
- **Tavily**: Web search
- **Serper**: Google search API
- **Wikipedia**: Knowledge lookup
- **WolframAlpha**: Computational knowledge
- **GitHub**: Repository operations
- **Slack/Discord**: Messaging
- **Email**: Send/receive emails

### Hands-on Tutorials
See: `06_web_search_tools.py`, `07_api_integrations.py`

## 5.4 Tool Safety & Validation

### Best Practices
- Input validation and sanitization
- Rate limiting and quotas
- Error handling and retries
- Logging and monitoring
- Permission management
- Sandboxing for code execution

### Hands-on Tutorials
See: `08_tool_safety.py`, `09_validation_patterns.py`

## Learning Objectives

By the end of Phase 5, you should be able to:
- [ ] Implement function calling with OpenAI/Anthropic
- [ ] Create custom tools for agents
- [ ] Integrate external APIs as tools
- [ ] Handle tool errors gracefully
- [ ] Implement safe code execution
- [ ] Build tool validators
- [ ] Monitor tool usage and costs

## Projects

### Project 5.1: Research Agent with Tools
Build an agent that searches web, reads docs, and synthesizes info.

### Project 5.2: DevOps Assistant
Create an agent that can check logs, restart services, deploy code.

### Project 5.3: Data Analysis Agent
Build an agent that can query databases and visualize results.

## Tool Design Patterns

### 1. Wrapper Pattern
```python
class WebSearchTool:
    def __init__(self, api_key):
        self.client = SearchAPI(api_key)
    
    def search(self, query: str) -> List[Dict]:
        # Validation
        # Call API
        # Format results
        return results
```

### 2. Decorator Pattern
```python
@tool_decorator
def calculate(expression: str) -> float:
    """Safely evaluate math expressions."""
    return eval(expression, {"__builtins__": {}})
```

### 3. Factory Pattern
```python
def create_tool(tool_type: str) -> BaseTool:
    if tool_type == "search":
        return WebSearchTool()
    elif tool_type == "calculator":
        return CalculatorTool()
```

## Estimated Time: 3-4 weeks
- Study: 12-15 hours
- Hands-on: 20-25 hours
- Projects: 15-20 hours

## Resources
- [OpenAI Function Calling](https://platform.openai.com/docs/guides/function-calling)
- [Anthropic Tool Use](https://docs.anthropic.com/claude/docs/tool-use)
- [LangChain Tools](https://python.langchain.com/docs/modules/agents/tools/)
- [Building LLM Tools Course](https://www.deeplearning.ai/)
