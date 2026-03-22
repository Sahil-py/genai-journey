"""
Pydantic Models for AI Applications

Learn how to use Pydantic for data validation and type safety.
Essential for building robust AI applications.
"""

from typing import List, Optional, Literal
from datetime import datetime
from pydantic import BaseModel, Field, field_validator, model_validator
from enum import Enum


# Example 1: Basic Models
class Message(BaseModel):
    """Represents a chat message."""
    role: Literal["system", "user", "assistant"]
    content: str
    timestamp: datetime = Field(default_factory=datetime.now)
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "role": "user",
                    "content": "Hello, how are you?",
                }
            ]
        }
    }


# Example 2: LLM Configuration
class LLMConfig(BaseModel):
    """Configuration for LLM API calls."""
    model: str = Field(default="gpt-4-turbo-preview", description="Model to use")
    temperature: float = Field(default=0.7, ge=0.0, le=2.0, description="Sampling temperature")
    max_tokens: int = Field(default=1000, gt=0, le=4096, description="Maximum tokens to generate")
    top_p: float = Field(default=1.0, ge=0.0, le=1.0, description="Nucleus sampling parameter")
    frequency_penalty: float = Field(default=0.0, ge=-2.0, le=2.0)
    presence_penalty: float = Field(default=0.0, ge=-2.0, le=2.0)
    
    @field_validator("temperature")
    @classmethod
    def validate_temperature(cls, v: float) -> float:
        """Warn if temperature is too high."""
        if v > 1.5:
            print(f"Warning: High temperature ({v}) may produce unpredictable results")
        return v


# Example 3: Conversation Management
class Conversation(BaseModel):
    """Represents a conversation with message history."""
    id: str = Field(default_factory=lambda: f"conv_{datetime.now().timestamp()}")
    messages: List[Message] = Field(default_factory=list)
    system_prompt: Optional[str] = None
    max_history: int = Field(default=10, description="Maximum messages to keep")
    
    def add_message(self, role: Literal["user", "assistant"], content: str):
        """Add a message to the conversation."""
        msg = Message(role=role, content=content)
        self.messages.append(msg)
        
        # Trim history if needed
        if len(self.messages) > self.max_history:
            self.messages = self.messages[-self.max_history:]
    
    def get_formatted_messages(self) -> List[dict]:
        """Format messages for API calls."""
        formatted = []
        if self.system_prompt:
            formatted.append({"role": "system", "content": self.system_prompt})
        formatted.extend([{"role": msg.role, "content": msg.content} for msg in self.messages])
        return formatted


# Example 4: Agent Configuration
class ToolConfig(BaseModel):
    """Configuration for an agent tool."""
    name: str
    description: str
    enabled: bool = True
    parameters: dict = Field(default_factory=dict)


class AgentConfig(BaseModel):
    """Configuration for an AI agent."""
    name: str
    description: str
    llm_config: LLMConfig = Field(default_factory=LLMConfig)
    tools: List[ToolConfig] = Field(default_factory=list)
    system_prompt: str = "You are a helpful AI assistant."
    memory_enabled: bool = True
    max_iterations: int = Field(default=5, gt=0, le=20)
    
    @model_validator(mode='after')
    def validate_agent(self):
        """Validate the entire agent configuration."""
        if self.max_iterations > 10 and not self.memory_enabled:
            print("Warning: High max_iterations without memory may be inefficient")
        return self


# Example 5: API Response Models
class LLMUsage(BaseModel):
    """Token usage information."""
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int
    
    @property
    def cost_estimate(self) -> float:
        """Rough cost estimate (GPT-4 pricing as example)."""
        prompt_cost = self.prompt_tokens * 0.00003
        completion_cost = self.completion_tokens * 0.00006
        return prompt_cost + completion_cost


class LLMResponse(BaseModel):
    """Response from an LLM API."""
    content: str
    model: str
    finish_reason: Literal["stop", "length", "content_filter"] = "stop"
    usage: LLMUsage
    response_time: float = Field(description="Response time in seconds")
    
    def print_summary(self):
        """Print a summary of the response."""
        print(f"\n{'='*60}")
        print(f"Model: {self.model}")
        print(f"Response Time: {self.response_time:.2f}s")
        print(f"Tokens: {self.usage.total_tokens} (cost: ${self.usage.cost_estimate:.4f})")
        print(f"Finish Reason: {self.finish_reason}")
        print(f"{'='*60}")
        print(f"\n{self.content}\n")


# Example 6: Validation in action
def demo_pydantic():
    """Demonstrate Pydantic usage."""
    print("=" * 60)
    print("Pydantic Models for AI Applications")
    print("=" * 60)
    
    # Create a message
    print("\n1. Creating Messages")
    msg1 = Message(role="user", content="Hello!")
    msg2 = Message(role="assistant", content="Hi there! How can I help?")
    print(f"User: {msg1.content}")
    print(f"Assistant: {msg2.content}")
    
    # Create LLM config
    print("\n2. LLM Configuration")
    config = LLMConfig(temperature=0.8, max_tokens=2000)
    print(config.model_dump_json(indent=2))
    
    # Create and use conversation
    print("\n3. Conversation Management")
    conv = Conversation(system_prompt="You are a helpful coding assistant.")
    conv.add_message("user", "How do I use async in Python?")
    conv.add_message("assistant", "To use async in Python, you need to...")
    print(f"Conversation ID: {conv.id}")
    print(f"Messages: {len(conv.messages)}")
    print(f"Formatted: {conv.get_formatted_messages()}")
    
    # Create agent config
    print("\n4. Agent Configuration")
    tools = [
        ToolConfig(name="web_search", description="Search the web"),
        ToolConfig(name="calculator", description="Perform calculations"),
    ]
    agent = AgentConfig(
        name="Research Assistant",
        description="An agent that helps with research",
        tools=tools,
        max_iterations=5
    )
    print(agent.model_dump_json(indent=2))
    
    # Parse API response
    print("\n5. API Response Handling")
    response = LLMResponse(
        content="Here's how to use async/await in Python...",
        model="gpt-4-turbo",
        usage=LLMUsage(prompt_tokens=50, completion_tokens=200, total_tokens=250),
        response_time=1.5
    )
    response.print_summary()
    
    # Validation error example
    print("\n6. Validation Errors")
    try:
        bad_config = LLMConfig(temperature=3.0)  # Too high!
    except Exception as e:
        print(f"Validation error: {e}")
    
    print("\n" + "=" * 60)
    print("Key Takeaways:")
    print("1. Pydantic provides automatic validation")
    print("2. Use Field() to add constraints and defaults")
    print("3. Validators help enforce business logic")
    print("4. Models can be serialized to/from JSON")
    print("5. Type hints make code self-documenting")
    print("=" * 60)


if __name__ == "__main__":
    demo_pydantic()
