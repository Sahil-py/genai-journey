# Phase 3: Agent Frameworks Deep Dive

## Module Overview
Master LangChain, CrewAI, and other frameworks for building production agents.

## 3.1 LangChain Mastery

### Core Concepts
- **Chains**: Sequential operations (LLMChain, SequentialChain)
- **Agents**: Dynamic tool selection with ReAct pattern
- **Tools**: Function calling and external integrations
- **Retrievers**: Document search and RAG
- **Memory**: Buffer, Summary, Vector store
- **Callbacks**: Logging, monitoring, streaming

### LangGraph
- State machines for complex workflows
- Conditional routing
- Human-in-the-loop patterns
- Error handling and retries

### Hands-on Tutorials
See: `01_langchain_chains.py`, `02_langchain_agents.py`, `03_langgraph_basics.py`

## 3.2 CrewAI

### Concepts
- **Roles**: Define agent expertise
- **Tasks**: Specific goals with expected output
- **Crews**: Teams of collaborative agents
- **Processes**: Sequential vs Hierarchical

### Hands-on Tutorials
See: `04_crewai_basics.py`, `05_crewai_advanced.py`

## 3.3 AutoGen

### Concepts
- Conversational agents
- Code execution capabilities
- Group chat patterns
- Human proxy agents

### Hands-on Tutorials
See: `06_autogen_intro.py`, `07_autogen_group_chat.py`

## Learning Objectives

By the end of Phase 3, you should be able to:
- [ ] Build complex chains with LangChain
- [ ] Create agents that use multiple tools
- [ ] Implement RAG (Retrieval Augmented Generation)
- [ ] Use LangGraph for state machines
- [ ] Build multi-agent teams with CrewAI
- [ ] Implement code-executing agents with AutoGen
- [ ] Choose the right framework for your use case

## Projects

### Project 3.1: RAG System
Build a document Q&A system with vector search.

### Project 3.2: Research Crew
Create a team of agents that research, analyze, and write reports.

### Project 3.3: Code Generation Agent
Build an agent that generates, tests, and fixes code.

## Framework Comparison

| Feature | LangChain | CrewAI | AutoGen |
|---------|-----------|--------|---------|
| Complexity | High | Medium | Medium |
| Flexibility | Very High | Medium | High |
| Learning Curve | Steep | Gentle | Medium |
| Best For | Complex workflows | Team collaboration | Code generation |
| Documentation | Excellent | Good | Good |

## Estimated Time: 4-5 weeks
- Study: 20-25 hours
- Hands-on: 30-40 hours
- Projects: 20-30 hours

## Resources
- [LangChain Docs](https://python.langchain.com/)
- [LangGraph Tutorial](https://langchain-ai.github.io/langgraph/)
- [CrewAI Cookbook](https://docs.crewai.com/examples/example/)
- [AutoGen Examples](https://microsoft.github.io/autogen/docs/Examples/)
